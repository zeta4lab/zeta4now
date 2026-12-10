from __future__ import annotations

import ipaddress
import mimetypes
import re
import sys
import warnings
from datetime import date, datetime
from filecmp import cmp
from pathlib import Path
from typing import BinaryIO
from urllib.parse import unquote, urlsplit

import yaml
from markdown_it import MarkdownIt
from markdown_it.token import Token
from PIL import Image, UnidentifiedImageError

ARTICLE_PATH_RE = re.compile(
    r"^news/(?:(?P<lang>en)/)?(?P<topic>(?!en/)[^/]+)/(?P<year>[1-9]\d{3})/"
    r"(?P<month>0[1-9]|1[0-2])/(?P<slug>[^/]+)\.md$"
)
SERIES_PATH_RE = re.compile(
    r"^series/(?:(?P<lang>en)/)?(?P<slug>(?!en$)[^/]+)\.md$"
)
SERIES_SLUG_RE = re.compile(r"^[a-z0-9가-힣][a-z0-9가-힣_-]{0,179}$")
FRONTMATTER_RE = re.compile(r"\A---\r?\n([\s\S]*?)\r?\n---\r?\n")
ATTRIBUTION_TEXT_RE = re.compile(
    r"^사진:\s*(.*?)\s*·\s*출처:\s*(https://\S+)\s*·\s*라이선스:\s*(.*?)$",
    re.IGNORECASE,
)
ATTRIBUTION_TEXT_RE_EN = re.compile(
    r"^Photo:\s*(.*?)\s*·\s*Source:\s*(https://\S+)\s*·\s*License:\s*(.*?)$",
    re.IGNORECASE,
)
BARE_EXTERNAL_URL_RE = re.compile(
    r"(?i)(?<![\w])(?:(?:(?:https?|ftp):)?//[^\s<]+|www\.[^\s<]+)"
)
BARE_EMAIL_RE = re.compile(
    r"(?i)(?<![\w.+-])[a-z0-9.!#$%&'*+/=?^_`{|}~-]+@[a-z0-9.-]+\.[a-z]{2,}"
)
ALLOWED_IMAGE_EXTENSIONS = {".webp", ".jpg", ".jpeg", ".png"}
VIDEO_EXTENSIONS = {
    ".mkv",
    ".avi",
    ".mpeg",
    ".mpg",
    ".ogv",
    ".wmv",
    ".flv",
    ".vob",
    ".y4m",
    ".rm",
    ".rmvb",
    ".mxf",
    ".h264",
    ".264",
    ".avc",
    ".h265",
    ".265",
    ".hevc",
    ".m4v",
    ".mjpeg",
    ".mjpg",
    ".obu",
    ".vvc",
    ".h266",
    ".266",
}
SHARED_BMFF_EXTENSIONS = {".mp4", ".mov", ".3gp", ".3g2", ".f4v"}
SHARED_MPEG_TS_EXTENSIONS = {".ts", ".mts", ".m2ts"}
# 음성만 담을 수도 있는 컨테이너는 확장자의 MIME 추정(운영체제 mime.types에 따라 다름) 대신 내용으로 판정한다.
SHARED_AV_EXTENSIONS = {".webm", ".asf"}
MAX_MARKDOWN_BYTES = 1_000_000
MAX_IMAGE_BYTES = 10_000_000
MAX_IMAGE_PIXELS = 20_000_000
MAX_IMAGE_DIMENSION = 8_000
MAX_VIDEO_SCAN_BYTES = 1_000_000
COMMONMARK = MarkdownIt("commonmark")
EBML_HEADER = b"\x1a\x45\xdf\xa3"
ASF_HEADER = b"\x30\x26\xb2\x75\x8e\x66\xcf\x11\xa6\xd9\x00\xaa\x00\x62\xce\x6c"
ASF_STREAM_PROPERTIES = (
    b"\x91\x07\xdc\xb7\xb7\xa9\xcf\x11\x8e\xe6\x00\xc0\x0c\x20\x53\x65"
)
ASF_VIDEO_MEDIA = b"\xc0\xef\x19\xbc\x4d\x5b\xcf\x11\xa8\xfd\x00\x80\x5f\x5c\x44\x2b"
AUTO_DISCLOSURE = "이 글은 공개 출처를 바탕으로 AI가 자동 생성했으며, 중요한 판단 전에는 연결된 원문을 확인해야 합니다."
REVIEWED_DISCLOSURE = (
    "이 글은 공개 출처를 바탕으로 AI가 자동 생성한 초안을 검토해 발행했으며, "
    "중요한 판단 전에는 연결된 원문을 확인해야 합니다."
)
REVIEWED_DISCLOSURE_EN = (
    "This article was drafted with AI from public sources and reviewed by the editor "
    "before publication. Please verify the linked primary sources before making important decisions."
)
AI_DISCLOSURES = {AUTO_DISCLOSURE, REVIEWED_DISCLOSURE}
AI_DISCLOSURES_BY_LANG = {
    "ko": AI_DISCLOSURES,
    "en": {REVIEWED_DISCLOSURE_EN},
}
REVIEWED_DISCLOSURE_BY_LANG = {
    "ko": REVIEWED_DISCLOSURE,
    "en": REVIEWED_DISCLOSURE_EN,
}
SOURCE_HEADING_BY_LANG = {
    "ko": "출처",
    "en": "Sources",
}
# 사람의 검토 없이 발행할 수 있는 자동 생성기. 그 밖의 AI 작성 문서는 데스크 검토 고지를 사용한다.
AUTO_GENERATORS = {"zeta4s", "zeta4now-mcp"}


def contains_html(tokens: list[Token]) -> bool:
    return any(
        token.type in {"html_block", "html_inline"}
        or contains_html(token.children or [])
        for token in tokens
    )


def plain_alt(image: Token) -> str:
    return "".join(
        token.content
        for token in image.children or []
        if token.type in {"text", "text_special", "code_inline"}
    )


def image_destination_syntax(value: str) -> str | None:
    value = value.strip()
    if not value.startswith("![") or "\n" in value or "\r" in value:
        return None
    depth = 1
    escaped = False
    for index, character in enumerate(value[2:], 2):
        if escaped:
            escaped = False
            continue
        if character == "\\":
            escaped = True
        elif character == "[":
            depth += 1
        elif character == "]":
            depth -= 1
            if depth == 0:
                if (
                    index + 2 > len(value)
                    or value[index + 1] != "("
                    or not value.endswith(")")
                ):
                    return None
                return value[index + 2 : -1]
    return None


def raw_image_path(value: str) -> str:
    value = value.strip()
    if value.startswith("<"):
        escaped = False
        for index, character in enumerate(value[1:], 1):
            if character == ">" and not escaped:
                return value[: index + 1]
            escaped = character == "\\" and not escaped
            if character != "\\":
                escaped = False
        return value

    depth = 0
    escaped = False
    for index, character in enumerate(value):
        if escaped:
            escaped = False
            continue
        if character == "\\":
            escaped = True
        elif character == "(":
            depth += 1
        elif character == ")" and depth:
            depth -= 1
        elif character.isspace() and depth == 0:
            return value[:index]
    return value


def valid_https_url(value: str) -> bool:
    if re.search(r"%(?![0-9A-Fa-f]{2})", value) or any(
        character.isspace() for character in value
    ):
        return False
    try:
        parsed = urlsplit(value)
        _port = parsed.port
        hostname = parsed.hostname or ""
        if parsed.username is not None or parsed.password is not None:
            return False
        try:
            ipaddress.ip_address(hostname)
        except ValueError:
            ascii_hostname = hostname.encode("idna").decode("ascii")
            labels = ascii_hostname.rstrip(".").split(".")
            if not labels or any(
                not label
                or len(label) > 63
                or label.startswith("-")
                or label.endswith("-")
                or not re.fullmatch(r"[A-Za-z0-9-]+", label)
                for label in labels
            ):
                return False
    except (UnicodeError, ValueError):
        return False
    return parsed.scheme == "https" and bool(hostname)


def valid_article_link(value: str) -> bool:
    return value.startswith("#") or valid_https_url(value)


def has_invalid_bare_link(tokens: list[Token]) -> bool:
    for parent in tokens:
        link_depth = 0
        for token in parent.children or []:
            if token.type == "link_open":
                link_depth += 1
            elif token.type == "link_close":
                link_depth -= 1
            elif token.type == "text" and link_depth == 0:
                if BARE_EMAIL_RE.search(token.content):
                    return True
                for match in BARE_EXTERNAL_URL_RE.finditer(token.content):
                    if not valid_article_link(match.group(0).rstrip(".,;:!?)]}")):
                        return True
    return False


def attribution_after(
    tokens: list[Token], inline_index: int, lang: str = "ko"
) -> re.Match[str] | None:
    expected = ("paragraph_close", "paragraph_open", "inline", "paragraph_close")
    following = tokens[inline_index + 1 : inline_index + 5]
    if (
        len(following) != len(expected)
        or tuple(token.type for token in following) != expected
    ):
        return None
    inline = tokens[inline_index]
    attribution = following[2]
    if attribution.level != inline.level:
        return None
    children = attribution.children or []
    if [child.type for child in children] != ["em_open", "text", "em_close"]:
        return None
    pattern = ATTRIBUTION_TEXT_RE_EN if lang == "en" else ATTRIBUTION_TEXT_RE
    return pattern.fullmatch(children[1].content)


def article_images(markdown: str, lang: str = "ko") -> list[tuple[str, str, str, bool]]:
    tokens = COMMONMARK.parse(markdown)
    if contains_html(tokens):
        raise ValueError("원시 HTML은 허용하지 않습니다")
    if any(
        token.type == "link_open"
        and not valid_article_link(str(token.attrGet("href") or ""))
        for parent in tokens
        for token in (parent.children or [])
    ):
        raise ValueError("링크는 문서 내부 앵커 또는 유효한 HTTPS URL이어야 합니다")
    if has_invalid_bare_link(tokens):
        raise ValueError(
            "bare 외부 URL과 이메일 주소는 허용하지 않으며 HTTPS 링크를 사용해야 합니다"
        )

    images: list[tuple[str, str, str, bool]] = []
    for index, token in enumerate(tokens):
        if token.type != "inline":
            continue
        children = token.children or []
        image_tokens = [child for child in children if child.type == "image"]
        if not image_tokens:
            continue
        visible_children = [
            child for child in children if child.type != "text" or child.content.strip()
        ]
        if len(image_tokens) != 1 or visible_children != image_tokens:
            raise ValueError("사진은 문단에서 단독으로 사용해야 합니다")
        syntax = image_destination_syntax(token.content)
        if syntax is None:
            raise ValueError("사진은 한 줄 inline Markdown 문법만 사용할 수 있습니다")
        alt = plain_alt(image_tokens[0]).strip()
        if not alt:
            raise ValueError("사진 대체 텍스트가 비어 있습니다")
        attribution = attribution_after(tokens, index, lang)
        attribution_valid = bool(
            attribution
            and attribution.group(1).strip()
            and valid_https_url(attribution.group(2))
            and attribution.group(3).strip()
        )
        images.append(
            (
                alt,
                (image_tokens[0].attrGet("src") or "").strip(),
                raw_image_path(syntax),
                attribution_valid,
            )
        )
    return images


def has_source_footer(
    markdown: str, require_disclosure: bool, lang: str = "ko"
) -> bool:
    expected_heading = SOURCE_HEADING_BY_LANG.get(lang, "출처")
    tokens = COMMONMARK.parse(markdown)
    source_headings = [
        token
        for index, token in enumerate(tokens)
        if token.type == "heading_open"
        and token.tag == "h2"
        and token.markup == "##"
        and token.level == 0
        and index + 1 < len(tokens)
        and tokens[index + 1].type == "inline"
        and tokens[index + 1].content.strip() == expected_heading
    ]
    if len(source_headings) != 1 or not source_headings[0].map:
        return False
    footer = (
        "".join(markdown.splitlines(keepends=True)[source_headings[0].map[1] :])
        .strip()
        .replace("\r\n", "\n")
        .replace("\r", "\n")
    )
    source_block, separator, disclosure = footer.partition("\n\n---\n\n")
    source_tokens = COMMONMARK.parse(source_block.strip())
    list_pairs = {
        "bullet_list_open": "bullet_list_close",
        "ordered_list_open": "ordered_list_close",
    }
    if not source_tokens or source_tokens[0].type not in list_pairs:
        return False
    if source_tokens[-1].type != list_pairs[source_tokens[0].type]:
        return False

    has_link = False
    index = 1
    while index < len(source_tokens) - 1:
        item = source_tokens[index : index + 5]
        if len(item) != 5 or [token.type for token in item] != [
            "list_item_open",
            "paragraph_open",
            "inline",
            "paragraph_close",
            "list_item_close",
        ]:
            return False
        if [token.level for token in item] != [1, 2, 3, 2, 1]:
            return False
        if any(
            child.type == "link_open"
            and valid_https_url(str(child.attrGet("href") or ""))
            for child in item[2].children or []
        ):
            has_link = True
        index += 5
    if index != len(source_tokens) - 1:
        return False
    if not has_link:
        return False
    if not separator:
        return not require_disclosure
    return disclosure.strip() in AI_DISCLOSURES_BY_LANG.get(lang, AI_DISCLOSURES)


def relative_name(root: Path, candidate: Path) -> str:
    return candidate.relative_to(root).as_posix()


def has_annex_b_video(header: bytes) -> bool:
    starts = list(re.finditer(b"\x00\x00\x00\x01|\x00\x00\x01", header))
    h264_types: set[int] = set()
    hevc_types: set[int] = set()
    for index, match in enumerate(starts):
        payload_start = match.end()
        payload_end = (
            starts[index + 1].start() if index + 1 < len(starts) else len(header)
        )
        payload = header[payload_start:payload_end]
        if not payload:
            continue
        h264_types.add(payload[0] & 0x1F)
        if len(payload) >= 2:
            hevc_types.add((payload[0] >> 1) & 0x3F)
    coherent_h264 = {7, 8} <= h264_types and bool(h264_types & {1, 2, 3, 4, 5})
    coherent_hevc = {32, 33, 34} <= hevc_types and bool(hevc_types & set(range(32)))
    return coherent_h264 or coherent_hevc


def has_ogg_video(candidate: Path, offset: int = 0) -> bool:
    pending_packets: dict[int, bytearray] = {}
    identification_streams: set[int] = set()
    try:
        with candidate.open("rb") as stream:
            stream.seek(offset)
            while header := stream.read(27):
                if len(header) != 27 or not header.startswith(b"OggS"):
                    return False
                segment_table = stream.read(header[26])
                if len(segment_table) != header[26]:
                    return False
                body_size = sum(segment_table)
                body = stream.read(body_size)
                if len(body) != body_size:
                    return False
                serial = int.from_bytes(header[14:18], "little")
                continued = bool(header[5] & 0x01)
                beginning = bool(header[5] & 0x02)
                if beginning:
                    pending_packets[serial] = bytearray()
                    identification_streams.add(serial)
                elif continued != bool(pending_packets.get(serial)):
                    pending_packets.pop(serial, None)
                    identification_streams.discard(serial)

                packet = pending_packets.setdefault(serial, bytearray())
                body_offset = 0
                for segment_length in segment_table:
                    packet.extend(body[body_offset : body_offset + segment_length])
                    body_offset += segment_length
                    if segment_length == 255:
                        continue
                    if serial in identification_streams:
                        if packet.startswith(
                            (b"\x80theora", b"OVP80", b"BBCD", b"\x01video")
                        ):
                            return True
                        identification_streams.remove(serial)
                    packet.clear()
    except OSError:
        return False
    return False


def leading_id3_size(header: bytes) -> int:
    if len(header) < 10 or not header.startswith(b"ID3"):
        return 0
    size_bytes = header[6:10]
    if any(value & 0x80 for value in size_bytes):
        return 0
    size = sum(value << shift for value, shift in zip(size_bytes, (21, 14, 7, 0)))
    return 10 + size + (10 if header[5] & 0x10 else 0)


def has_mpeg_transport_stream(data: bytes) -> bool:
    video_stream_types = {
        0x01,  # MPEG-1 Video
        0x02,  # MPEG-2 Video
        0x10,  # MPEG-4 Visual
        0x1B,  # H.264/AVC
        0x1E,  # Auxiliary video
        0x1F,  # AVC SVC sub-bitstream
        0x20,  # AVC MVC sub-bitstream
        0x21,  # JPEG 2000 video
        0x22,  # MPEG-2 additional view
        0x23,  # AVC additional view
        0x24,  # H.265/HEVC
        0x25,  # HEVC temporal subset
        0x26,  # AVC MVCD sub-bitstream
        0x28,  # HEVC enhancement sub-partition
        0x29,  # HEVC temporal enhancement sub-partition
        0x2A,  # HEVC view enhancement sub-partition
        0x2B,  # HEVC temporal view enhancement sub-partition
        0x2C,  # Green access units for video
        0x2F,  # Quality access units for video
        0x31,  # HEVC motion-constrained tile-set substream
        0x33,  # H.266/VVC
        0x34,  # VVC temporal subset
        0x35,  # EVC
        0x36,  # LCEVC
        0x42,  # AVS
        0xD1,  # Dirac
        0xEA,  # VC-1
    }
    private_video_identifiers = {
        b"AV01",
        b"AVC1",
        b"H264",
        b"HEVC",
        b"VP09",
        b"VVC1",
        b"EVC1",
    }

    def has_private_video_registration(descriptors: bytes) -> bool:
        offset = 0
        while offset + 2 <= len(descriptors):
            tag = descriptors[offset]
            length = descriptors[offset + 1]
            payload_start = offset + 2
            payload_end = payload_start + length
            if payload_end > len(descriptors):
                return False
            if (
                tag == 0x05
                and length >= 4
                and descriptors[payload_start : payload_start + 4]
                in private_video_identifiers
            ):
                return True
            offset = payload_end
        return False

    def drain_sections(
        pid: int,
        buffers: dict[int, bytearray],
        sections: list[tuple[int, bytes]],
    ) -> None:
        buffer = buffers[pid]
        while len(buffer) >= 3:
            if buffer[0] == 0xFF:
                buffer.clear()
                return
            section_length = ((buffer[1] & 0x0F) << 8) | buffer[2]
            if section_length > 1021:
                buffer.clear()
                return
            section_end = 3 + section_length
            if len(buffer) < section_end:
                return
            sections.append((pid, bytes(buffer[:section_end])))
            del buffer[:section_end]

    for packet_size in (188, 192, 204, 208):
        offset = data.find(b"\x47")
        while offset >= 0 and offset + packet_size * 4 + 4 <= len(data):
            valid = True
            for index in range(5):
                packet = offset + packet_size * index
                if data[packet] != 0x47 or data[packet + 1] & 0x80:
                    valid = False
                    break
                adaptation_control = (data[packet + 3] >> 4) & 0x03
                if adaptation_control == 0:
                    valid = False
                    break
                if adaptation_control in {2, 3} and data[packet + 4] > packet_size - 5:
                    valid = False
                    break
            if valid:
                pmt_pids: set[int] = set()
                sections: list[tuple[int, bytes]] = []
                buffers: dict[int, bytearray] = {}
                continuity: dict[int, int] = {}

                packet_offset = offset
                while packet_offset + 188 <= len(data):
                    packet = data[packet_offset : packet_offset + 188]
                    packet_offset += packet_size
                    if packet[0] != 0x47 or packet[1] & 0x80:
                        continue
                    adaptation_control = (packet[3] >> 4) & 0x03
                    if adaptation_control not in {1, 3}:
                        continue
                    payload_offset = 4
                    if adaptation_control == 3:
                        payload_offset += 1 + packet[4]
                    if payload_offset >= 188:
                        continue
                    pid = ((packet[1] & 0x1F) << 8) | packet[2]
                    counter = packet[3] & 0x0F
                    if pid in continuity:
                        if counter == continuity[pid]:
                            continue
                        if counter != (continuity[pid] + 1) & 0x0F:
                            buffers.pop(pid, None)
                    continuity[pid] = counter
                    payload = packet[payload_offset:188]
                    if packet[1] & 0x40:
                        if not payload:
                            continue
                        pointer = payload[0]
                        if 1 + pointer > len(payload):
                            buffers.pop(pid, None)
                            continue
                        if pid in buffers and pointer:
                            buffers[pid].extend(payload[1 : 1 + pointer])
                            drain_sections(pid, buffers, sections)
                        buffers[pid] = bytearray(payload[1 + pointer :])
                    elif pid in buffers:
                        buffers[pid].extend(payload)
                    else:
                        continue
                    drain_sections(pid, buffers, sections)

                for pid, payload in sections:
                    if pid == 0 and payload[0] == 0x00 and len(payload) >= 12:
                        entries_end = len(payload) - 4
                        for entry in range(8, entries_end - 3, 4):
                            program = int.from_bytes(payload[entry : entry + 2], "big")
                            if program:
                                pmt_pids.add(
                                    ((payload[entry + 2] & 0x1F) << 8)
                                    | payload[entry + 3]
                                )
                complete_pmt_pids: set[int] = set()
                for pid, payload in sections:
                    if pid not in pmt_pids or payload[0] != 0x02 or len(payload) < 16:
                        continue
                    program_info_length = ((payload[10] & 0x0F) << 8) | payload[11]
                    entry = 12 + program_info_length
                    entries_end = len(payload) - 4
                    pmt_is_complete = entry <= entries_end
                    while entry + 5 <= entries_end:
                        stream_type = payload[entry]
                        info_length = ((payload[entry + 3] & 0x0F) << 8) | payload[
                            entry + 4
                        ]
                        info_start = entry + 5
                        info_end = info_start + info_length
                        if info_end > entries_end:
                            pmt_is_complete = False
                            break
                        if stream_type in video_stream_types or (
                            stream_type == 0x06
                            and has_private_video_registration(
                                payload[info_start:info_end]
                            )
                        ):
                            return True
                        entry += 5 + info_length
                    if entry != entries_end:
                        pmt_is_complete = False
                    if pmt_is_complete:
                        complete_pmt_pids.add(pid)
                # PAT가 알린 모든 program의 PMT를 bounded 구간에서 완전히
                # 검사하지 못했다면 영상 metadata가 뒤에 있을 수 있으므로 거부한다.
                return not pmt_pids or not pmt_pids.issubset(complete_pmt_pids)
            offset = data.find(b"\x47", offset + 1)
    return False


def has_ebml_video_track(candidate: Path, start: int = 0) -> bool:
    def read_vint(
        stream: BinaryIO, offset: int, *, identifier: bool
    ) -> tuple[int, int] | None:
        stream.seek(offset)
        first_data = stream.read(1)
        if not first_data:
            return None
        first = first_data[0]
        marker = 0x80
        length = 1
        while length <= 8 and not first & marker:
            marker >>= 1
            length += 1
        remainder = stream.read(length - 1)
        if length > 8 or len(remainder) != length - 1:
            return None
        value = first if identifier else first & (marker - 1)
        for byte in remainder:
            value = (value << 8) | byte
        return value, length

    segment_id = 0x18538067
    tracks_id = 0x1654AE6B
    track_entry_id = 0xAE
    track_type_id = 0x83

    def scan(stream: BinaryIO, scan_start: int, end: int, context: int = 0) -> bool:
        offset = scan_start
        while offset < end:
            identifier = read_vint(stream, offset, identifier=True)
            if not identifier:
                return False
            element_id, id_length = identifier
            size_field = read_vint(stream, offset + id_length, identifier=False)
            if not size_field:
                return False
            size, size_length = size_field
            payload_start = offset + id_length + size_length
            payload_end = (
                end if size == (1 << (7 * size_length)) - 1 else payload_start + size
            )
            if payload_end > end:
                return False
            if (
                context == track_entry_id
                and element_id == track_type_id
                and 1 <= size <= 8
            ):
                stream.seek(payload_start)
                if int.from_bytes(stream.read(size), "big") == 1:
                    return True
            child_context = (
                element_id
                if element_id in {segment_id, tracks_id, track_entry_id}
                else 0
            )
            if child_context and scan(
                stream, payload_start, payload_end, child_context
            ):
                return True
            offset = payload_end
        return False

    try:
        with candidate.open("rb") as stream:
            return scan(stream, start, candidate.stat().st_size)
    except OSError:
        return False


def has_asf_video_stream(candidate: Path, start: int = 0) -> bool:
    try:
        file_size = candidate.stat().st_size
        with candidate.open("rb") as stream:
            stream.seek(start)
            header = stream.read(30)
            if len(header) != 30 or header[:16] != ASF_HEADER:
                return False
            header_size = int.from_bytes(header[16:24], "little")
            object_count = int.from_bytes(header[24:28], "little")
            header_end = start + header_size
            if header_size < 30 or header_end > file_size or object_count > 10_000:
                return False
            offset = start + 30
            for _index in range(object_count):
                if offset + 24 > header_end:
                    return False
                stream.seek(offset)
                object_header = stream.read(24)
                object_size = int.from_bytes(object_header[16:24], "little")
                if object_size < 24 or offset + object_size > header_end:
                    return False
                if object_header[:16] == ASF_STREAM_PROPERTIES:
                    stream_type = stream.read(16)
                    if stream_type == ASF_VIDEO_MEDIA:
                        return True
                offset += object_size
    except OSError:
        return False
    return False


def has_exact_jpeg_container(payload: bytes) -> bool:
    if not payload.startswith(b"\xff\xd8"):
        return False
    offset = 2
    in_scan = False
    while offset < len(payload):
        if in_scan:
            marker_start = payload.find(b"\xff", offset)
            if marker_start < 0 or marker_start + 1 >= len(payload):
                return False
            marker_end = marker_start + 1
            while marker_end < len(payload) and payload[marker_end] == 0xFF:
                marker_end += 1
            if marker_end >= len(payload):
                return False
            marker = payload[marker_end]
            if marker == 0x00 or 0xD0 <= marker <= 0xD7:
                offset = marker_end + 1
                continue
            offset = marker_start
            in_scan = False
            continue

        if payload[offset] != 0xFF:
            return False
        marker_end = offset + 1
        while marker_end < len(payload) and payload[marker_end] == 0xFF:
            marker_end += 1
        if marker_end >= len(payload):
            return False
        marker = payload[marker_end]
        offset = marker_end + 1
        if marker == 0xD9:
            return offset == len(payload)
        if marker == 0x01 or marker == 0xD8 or 0xD0 <= marker <= 0xD7:
            continue
        if marker == 0x00 or offset + 2 > len(payload):
            return False
        segment_length = int.from_bytes(payload[offset : offset + 2], "big")
        if segment_length < 2 or offset + segment_length > len(payload):
            return False
        offset += segment_length
        if marker == 0xDA:
            in_scan = True
    return False


def has_video_iso_bmff_track(candidate: Path, start: int = 0) -> bool:
    containers = {b"moov", b"trak", b"mdia"}
    has_video = False

    def scan_boxes(stream: BinaryIO, offset: int, end: int, depth: int) -> bool:
        nonlocal has_video
        while offset + 8 <= end:
            stream.seek(offset)
            header = stream.read(16)
            if len(header) < 8:
                return False
            size = int.from_bytes(header[:4], "big")
            box_type = header[4:8]
            header_size = 8
            if size == 1:
                if len(header) < 16:
                    return False
                size = int.from_bytes(header[8:16], "big")
                header_size = 16
            elif size == 0:
                size = end - offset
            if size < header_size or offset + size > end:
                return False
            payload_start = offset + header_size
            if box_type == b"hdlr" and size >= header_size + 12:
                stream.seek(payload_start + 8)
                if stream.read(4) == b"vide":
                    has_video = True
            if (
                box_type in containers
                and depth < 4
                and scan_boxes(stream, payload_start, offset + size, depth + 1)
            ):
                has_video = True
            offset += size
        return has_video

    try:
        file_size = candidate.stat().st_size
        with candidate.open("rb") as stream:
            scan_boxes(stream, start, file_size, 0)
            return has_video
    except OSError:
        return False


def is_video_file(candidate: Path) -> bool:
    media_type, _encoding = mimetypes.guess_type(candidate.name)
    suffix = candidate.suffix.lower()
    if suffix in VIDEO_EXTENSIONS or bool(
        suffix
        not in SHARED_BMFF_EXTENSIONS | SHARED_MPEG_TS_EXTENSIONS | SHARED_AV_EXTENSIONS
        and media_type
        and media_type.startswith("video/")
    ):
        return True
    if candidate.is_symlink() or not candidate.is_file():
        return False
    if candidate.suffix.lower() in ALLOWED_IMAGE_EXTENSIONS and is_valid_image_file(
        candidate
    ):
        return False
    try:
        file_size = candidate.stat().st_size
        with candidate.open("rb") as stream:
            prefix = stream.read(10)
            scan_offset = leading_id3_size(prefix)
            if scan_offset > file_size:
                scan_offset = 10
            stream.seek(scan_offset)
            header = stream.read(MAX_VIDEO_SCAN_BYTES + 416)
    except OSError:
        return False
    if header.startswith(b"OggS"):
        return has_ogg_video(candidate, scan_offset)
    if header.startswith(EBML_HEADER):
        return has_ebml_video_track(candidate, scan_offset)
    if header.startswith(ASF_HEADER):
        return has_asf_video_stream(candidate, scan_offset)
    return (
        has_video_iso_bmff_track(candidate, scan_offset)
        or (header.startswith(b"RIFF") and header[8:12] == b"AVI ")
        or header.startswith(
            (
                b"DKIF",
                b"FLV",
                b"YUV4MPEG2",
                b".RMF",
                b"\x00\x00\x01\xba",
                b"\x00\x00\x01\xb3",
                b"\x06\x0e\x2b\x34\x02\x05\x01\x01\x0d\x01\x02",
            )
        )
        or has_annex_b_video(header)
        or has_mpeg_transport_stream(header)
    )


def is_valid_image_file(candidate: Path) -> bool:
    expected = {
        ".png": "PNG",
        ".jpg": "JPEG",
        ".jpeg": "JPEG",
        ".webp": "WEBP",
    }
    try:
        if candidate.stat().st_size > MAX_IMAGE_BYTES:
            return False
        payload = candidate.read_bytes()
        suffix = candidate.suffix.lower()
        if suffix == ".png":
            offset = 8
            if not payload.startswith(b"\x89PNG\r\n\x1a\n"):
                return False
            while offset + 12 <= len(payload):
                chunk_length = int.from_bytes(payload[offset : offset + 4], "big")
                chunk_type = payload[offset + 4 : offset + 8]
                offset += 12 + chunk_length
                if offset > len(payload):
                    return False
                if chunk_type == b"IEND":
                    if chunk_length != 0 or offset != len(payload):
                        return False
                    break
            else:
                return False
        elif suffix in {".jpg", ".jpeg"}:
            if not has_exact_jpeg_container(payload):
                return False
        elif suffix == ".webp":
            if (
                len(payload) < 12
                or payload[:4] != b"RIFF"
                or payload[8:12] != b"WEBP"
                or int.from_bytes(payload[4:8], "little") + 8 != len(payload)
            ):
                return False
        with warnings.catch_warnings():
            warnings.simplefilter("error", Image.DecompressionBombWarning)
            with Image.open(candidate) as image:
                width, height = image.size
                if (
                    bool(getattr(image, "is_animated", False))
                    or int(getattr(image, "n_frames", 1)) != 1
                    or width > MAX_IMAGE_DIMENSION
                    or height > MAX_IMAGE_DIMENSION
                    or width * height > MAX_IMAGE_PIXELS
                ):
                    return False
                image.load()
                return image.format == expected.get(candidate.suffix.lower())
    except (
        OSError,
        UnidentifiedImageError,
        Image.DecompressionBombError,
        Image.DecompressionBombWarning,
    ):
        return False


def inspect_image_content(candidate: Path) -> tuple[str | None, bool]:
    if candidate.is_symlink() or not candidate.is_file():
        return None, False
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("error", Image.DecompressionBombWarning)
            with Image.open(candidate) as image:
                return image.format, False
    except (Image.DecompressionBombError, Image.DecompressionBombWarning):
        return None, True
    except (
        OSError,
        UnidentifiedImageError,
    ):
        return None, False


TRACKING_STATUSES = {"ongoing", "closed"}
MAX_TRACKING_CHECKPOINTS = 20
MAX_TRACKING_NOTE_LENGTH = 120
SERIES_KINDS = {"serial", "special"}
SERIES_STATUSES = {"ongoing", "completed"}
MAX_SERIES_OUTLINE = 50
MAX_SERIES_SUBTITLE_LENGTH = 120
MAX_SERIES_LABEL_LENGTH = 40
MAX_SERIES_OUTLINE_TITLE_LENGTH = 120
MAX_SERIES_OUTLINE_EXPECTED_LENGTH = 60
SERIES_FRONTMATTER_KEYS = {
    "slug",
    "lang",
    "title",
    "subtitle",
    "summary",
    "kind",
    "status",
    "topic",
    "planned_parts",
    "cover",
    "cover_alt",
    "cover_credit",
    "started_at",
    "updated_at",
    "outline",
}


def checkpoint_date(value: object) -> date | None:
    """YAML이 날짜로 읽은 값과 YYYY-MM-DD 문자열을 모두 받는다."""
    if isinstance(value, datetime):
        return None
    if isinstance(value, date):
        return value
    if isinstance(value, str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        try:
            return date.fromisoformat(value)
        except ValueError:
            return None
    return None


def aware_datetime(value: object) -> datetime | None:
    """시간대가 있는 ISO 8601 값만 datetime으로 바꾼다."""
    try:
        parsed = value if isinstance(value, datetime) else datetime.fromisoformat(value)
    except (TypeError, ValueError):
        return None
    return parsed if parsed.tzinfo is not None else None


def validate_last_update(
    name: str,
    last_update: object,
    published: datetime | None,
    updated: datetime | None,
) -> list[str]:
    """추적 결과를 반영한 마지막 갱신(tracking.last_update)을 검사한다."""
    label = f"{name}: tracking.last_update"
    if not isinstance(last_update, dict) or set(last_update) != {"at", "note"}:
        return [f"{label}는 at과 note만 가진 mapping이어야 합니다"]
    errors: list[str] = []
    at = aware_datetime(last_update["at"])
    if at is None:
        errors.append(f"{label}.at은 시간대가 있는 ISO 8601이어야 합니다")
    else:
        if published and at < published:
            errors.append(f"{label}.at은 published_at보다 앞설 수 없습니다")
        # 추적 갱신도 내용 갱신이므로 updated_at이 그 시각 이후여야 한다.
        if updated is None or updated < at:
            errors.append(
                f"{label}.at을 쓰면 updated_at이 같은 시각이거나 그보다 뒤여야 합니다"
            )
    note = last_update["note"]
    if not isinstance(note, str) or not note.strip():
        errors.append(f"{label}.note 값이 필요합니다")
    elif len(note) > MAX_TRACKING_NOTE_LENGTH:
        errors.append(f"{label}.note는 {MAX_TRACKING_NOTE_LENGTH}자를 넘을 수 없습니다")
    return errors


def validate_tracking(
    name: str,
    tracking: object,
    published: datetime | None = None,
    updated: datetime | None = None,
) -> list[str]:
    """추적 기사 front matter(tracking)의 상태와 확인 일정을 검사한다."""
    if not isinstance(tracking, dict):
        return [f"{name}: front matter tracking은 mapping이어야 합니다"]
    errors: list[str] = []
    unknown = set(tracking) - {"status", "checkpoints", "last_update"}
    if unknown:
        errors.append(
            f"{name}: front matter tracking에 알 수 없는 키가 있습니다: "
            + ", ".join(sorted(map(str, unknown)))
        )
    status = tracking.get("status")
    if status not in TRACKING_STATUSES:
        errors.append(
            f"{name}: front matter tracking.status는 ongoing 또는 closed여야 합니다"
        )
    if "last_update" in tracking:
        errors.extend(
            validate_last_update(name, tracking["last_update"], published, updated)
        )
    checkpoints = tracking.get("checkpoints", [])
    if not isinstance(checkpoints, list):
        return [
            *errors,
            f"{name}: front matter tracking.checkpoints는 목록이어야 합니다",
        ]
    if status == "ongoing" and not checkpoints:
        errors.append(
            f"{name}: 추적 중(ongoing)인 기사에는 확인 일정이 하나 이상 필요합니다"
        )
    if len(checkpoints) > MAX_TRACKING_CHECKPOINTS:
        errors.append(
            f"{name}: front matter tracking.checkpoints는 {MAX_TRACKING_CHECKPOINTS}개를 넘을 수 없습니다"
        )
    for index, checkpoint in enumerate(checkpoints, start=1):
        label = f"{name}: tracking.checkpoints {index}번째 항목"
        if not isinstance(checkpoint, dict) or set(checkpoint) != {"date", "note"}:
            errors.append(f"{label}은 date와 note만 가진 mapping이어야 합니다")
            continue
        if checkpoint_date(checkpoint["date"]) is None:
            errors.append(f"{label}의 date는 YYYY-MM-DD 날짜여야 합니다")
        note = checkpoint["note"]
        if not isinstance(note, str) or not note.strip():
            errors.append(f"{label}의 note 값이 필요합니다")
        elif len(note) > MAX_TRACKING_NOTE_LENGTH:
            errors.append(
                f"{label}의 note는 {MAX_TRACKING_NOTE_LENGTH}자를 넘을 수 없습니다"
            )
    return errors


def validate_article_series(
    name: str,
    series: object,
) -> tuple[list[str], tuple[str, int] | None]:
    """기사 front matter의 series 참조(slug, part, label, in_feed)를 검사한다."""
    if not isinstance(series, dict):
        return [f"{name}: front matter series는 mapping이어야 합니다"], None
    errors: list[str] = []
    unknown = set(series) - {"slug", "part", "label", "in_feed"}
    if unknown:
        errors.append(
            f"{name}: front matter series에 알 수 없는 키가 있습니다: "
            + ", ".join(sorted(map(str, unknown)))
        )
    series_slug = series.get("slug")
    if (
        not isinstance(series_slug, str)
        or not series_slug.strip()
        or series_slug == "en"
        or not SERIES_SLUG_RE.fullmatch(series_slug)
    ):
        errors.append(f"{name}: front matter series.slug 형식이 올바르지 않습니다")
        series_slug = None
    part = series.get("part")
    if not isinstance(part, int) or isinstance(part, bool) or part < 1 or part > 1000:
        errors.append(f"{name}: front matter series.part는 1 이상의 정수여야 합니다")
        part = None
    if "label" in series:
        label = series["label"]
        if not isinstance(label, str) or not label.strip():
            errors.append(f"{name}: front matter series.label은 비어 있지 않은 문자열이어야 합니다")
        elif len(label.strip()) > MAX_SERIES_LABEL_LENGTH:
            errors.append(
                f"{name}: front matter series.label은 {MAX_SERIES_LABEL_LENGTH}자를 넘을 수 없습니다"
            )
    if "in_feed" in series and not isinstance(series["in_feed"], bool):
        errors.append(f"{name}: front matter series.in_feed는 boolean이어야 합니다")
    ref = (series_slug, part) if series_slug is not None and part is not None else None
    return errors, ref


def validate_series_body(markdown: str) -> list[str]:
    """시리즈 서문 본문에 원시 HTML, 잘못된 링크, 인라인 이미지가 없는지 검사한다."""
    tokens = COMMONMARK.parse(markdown)
    if contains_html(tokens):
        return ["원시 HTML은 허용하지 않습니다"]
    if any(
        token.type == "image"
        for parent in tokens
        for token in (parent.children or [])
    ):
        return ["시리즈 서문에는 인라인 이미지를 넣을 수 없으며 표지는 front matter cover로 지정해야 합니다"]
    if any(
        token.type == "link_open"
        and not valid_article_link(str(token.attrGet("href") or ""))
        for parent in tokens
        for token in (parent.children or [])
    ):
        return ["링크는 문서 내부 앵커 또는 유효한 HTTPS URL이어야 합니다"]
    if has_invalid_bare_link(tokens):
        return ["bare 외부 URL과 이메일 주소는 허용하지 않으며 HTTPS 링크를 사용해야 합니다"]
    return []


def validate_series_doc(
    root: Path,
    series_file: Path,
    referenced_series_images: set[Path] | None = None,
    valid_series: dict[tuple[str, str], str] | None = None,
) -> list[str]:
    errors: list[str] = []
    name = relative_name(root, series_file)
    path_match = SERIES_PATH_RE.fullmatch(name)
    if not path_match:
        return [f"{name}: 시리즈 경로 계약을 따르지 않습니다"]
    path_lang = path_match.group("lang") or "ko"
    path_slug = path_match.group("slug")
    if series_file.is_symlink():
        return [f"{name}: 시리즈 심볼릭 링크는 허용하지 않습니다"]
    if series_file.stat().st_size > MAX_MARKDOWN_BYTES:
        return [f"{name}: Markdown 크기가 {MAX_MARKDOWN_BYTES}바이트를 초과합니다"]

    try:
        markdown = series_file.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return [f"{name}: Markdown은 UTF-8이어야 합니다"]
    frontmatter_match = FRONTMATTER_RE.match(markdown)
    if not frontmatter_match:
        return [f"{name}: 시리즈 문서는 front matter가 필요합니다"]
    try:
        metadata = yaml.safe_load(frontmatter_match.group(1))
    except (yaml.YAMLError, ValueError):
        return [f"{name}: front matter YAML이 올바르지 않습니다"]
    if not isinstance(metadata, dict):
        return [f"{name}: front matter는 mapping이어야 합니다"]

    unknown = set(metadata) - SERIES_FRONTMATTER_KEYS
    if unknown:
        errors.append(
            f"{name}: front matter에 알 수 없는 키가 있습니다: "
            + ", ".join(sorted(map(str, unknown)))
        )

    slug = metadata.get("slug")
    if (
        not isinstance(slug, str)
        or slug == "en"
        or not SERIES_SLUG_RE.fullmatch(slug)
    ):
        errors.append(f"{name}: front matter slug 형식이 올바르지 않습니다")
    elif slug != path_slug:
        errors.append(f"{name}: front matter slug와 파일명이 일치하지 않습니다")
    elif valid_series is not None:
        key = (path_lang, slug)
        previous = valid_series.setdefault(key, name)
        if previous != name:
            errors.append(f"{name}: 시리즈 slug가 {previous} 문서와 중복됩니다: {slug}")

    if path_lang == "en":
        if metadata.get("lang") != "en":
            errors.append(
                f"{name}: 영어 시리즈(series/en/...)는 front matter lang: en이 필요합니다"
            )
    elif "lang" in metadata and metadata.get("lang") != "ko":
        errors.append(
            f"{name}: 한국어 시리즈의 front matter lang은 생략하거나 ko여야 합니다"
        )

    for field in ("title", "summary"):
        if not isinstance(metadata.get(field), str) or not metadata[field].strip():
            errors.append(f"{name}: front matter {field} 값이 필요합니다")

    if "subtitle" in metadata and metadata["subtitle"] is not None:
        subtitle = metadata["subtitle"]
        if not isinstance(subtitle, str) or not subtitle.strip():
            errors.append(f"{name}: front matter subtitle은 비어 있지 않은 문자열이어야 합니다")
        elif len(subtitle.strip()) > MAX_SERIES_SUBTITLE_LENGTH:
            errors.append(
                f"{name}: front matter subtitle은 {MAX_SERIES_SUBTITLE_LENGTH}자를 넘을 수 없습니다"
            )

    kind = metadata.get("kind")
    if kind not in SERIES_KINDS:
        errors.append(f"{name}: front matter kind는 serial 또는 special이어야 합니다")

    status = metadata.get("status")
    if status not in SERIES_STATUSES:
        errors.append(
            f"{name}: front matter status는 ongoing 또는 completed여야 합니다"
        )

    if "topic" in metadata and metadata["topic"] is not None:
        topic = metadata["topic"]
        if (
            not isinstance(topic, str)
            or topic == "en"
            or not re.fullmatch(r"[a-z0-9가-힣][a-z0-9가-힣_-]*", topic)
        ):
            errors.append(f"{name}: front matter topic 형식이 올바르지 않습니다")

    if "planned_parts" in metadata and metadata["planned_parts"] is not None:
        planned = metadata["planned_parts"]
        if not isinstance(planned, int) or isinstance(planned, bool) or planned < 1 or planned > 100:
            errors.append(
                f"{name}: front matter planned_parts는 1~100 사이의 정수여야 합니다"
            )

    started_at = metadata.get("started_at")
    started = aware_datetime(started_at)
    if started is None:
        errors.append(
            f"{name}: front matter started_at은 시간대가 있는 ISO 8601이어야 합니다"
        )

    updated_at = metadata.get("updated_at")
    updated = aware_datetime(updated_at) if updated_at is not None else None
    if updated_at is not None and updated is None:
        errors.append(
            f"{name}: front matter updated_at은 시간대가 있는 ISO 8601이어야 합니다"
        )
    if started and updated and updated < started:
        errors.append(
            f"{name}: front matter updated_at은 started_at보다 앞설 수 없습니다"
        )

    if "outline" in metadata and metadata["outline"] is not None:
        outline = metadata["outline"]
        if not isinstance(outline, list):
            errors.append(f"{name}: front matter outline은 목록이어야 합니다")
        elif len(outline) > MAX_SERIES_OUTLINE:
            errors.append(
                f"{name}: front matter outline은 {MAX_SERIES_OUTLINE}개를 넘을 수 없습니다"
            )
        else:
            seen_outline_parts: set[int] = set()
            for index, item in enumerate(outline, start=1):
                item_label = f"{name}: outline {index}번째 항목"
                if not isinstance(item, dict):
                    errors.append(f"{item_label}은 mapping이어야 합니다")
                    continue
                extra_keys = set(item) - {"part", "title", "expected"}
                if extra_keys:
                    errors.append(
                        f"{item_label}에 알 수 없는 키가 있습니다: "
                        + ", ".join(sorted(map(str, extra_keys)))
                    )
                item_part = item.get("part")
                if (
                    not isinstance(item_part, int)
                    or isinstance(item_part, bool)
                    or item_part < 1
                    or item_part > 1000
                ):
                    errors.append(f"{item_label}의 part는 1 이상의 정수여야 합니다")
                elif item_part in seen_outline_parts:
                    errors.append(f"{item_label}의 part({item_part})가 중복됩니다")
                else:
                    seen_outline_parts.add(item_part)
                item_title = item.get("title")
                if not isinstance(item_title, str) or not item_title.strip():
                    errors.append(f"{item_label}의 title 값이 필요합니다")
                elif len(item_title.strip()) > MAX_SERIES_OUTLINE_TITLE_LENGTH:
                    errors.append(
                        f"{item_label}의 title은 {MAX_SERIES_OUTLINE_TITLE_LENGTH}자를 넘을 수 없습니다"
                    )
                if "expected" in item and item["expected"] is not None:
                    expected = item["expected"]
                    if not isinstance(expected, str) or not expected.strip():
                        errors.append(f"{item_label}의 expected는 비어 있지 않은 문자열이어야 합니다")
                    elif len(expected.strip()) > MAX_SERIES_OUTLINE_EXPECTED_LENGTH:
                        errors.append(
                            f"{item_label}의 expected는 {MAX_SERIES_OUTLINE_EXPECTED_LENGTH}자를 넘을 수 없습니다"
                        )

    cover = metadata.get("cover")
    if cover is not None:
        if not isinstance(cover, str) or not cover.strip():
            errors.append(f"{name}: front matter cover는 문자열이어야 합니다")
        else:
            raw_cover = cover.strip()
            if (
                any(character.isspace() for character in raw_cover)
                or any(marker in raw_cover for marker in ("?", "#"))
                or re.search(r"%(?![0-9A-Fa-f]{2})", raw_cover)
            ):
                errors.append(
                    f"{name}: 표지 경로에 공백, 쿼리, 프래그먼트 또는 잘못된 인코딩을 사용할 수 없습니다"
                )
            else:
                try:
                    decoded = unquote(raw_cover, encoding="utf-8", errors="strict")
                except UnicodeDecodeError:
                    errors.append(
                        f"{name}: 표지 경로는 올바른 UTF-8 percent encoding을 사용해야 합니다"
                    )
                    decoded = ""
                if decoded:
                    parts = decoded.split("/")
                    if (
                        len(parts) != 3
                        or parts[:2] != [".", path_slug]
                        or not parts[-1]
                        or "\\" in decoded
                        or "\0" in decoded
                    ):
                        errors.append(
                            f"{name}: 표지 경로는 ./{path_slug}/<file> 형식이어야 합니다"
                        )
                    else:
                        image = series_file.parent / path_slug / parts[-1]
                        if referenced_series_images is not None:
                            referenced_series_images.add(image)
                        if image.suffix.lower() not in ALLOWED_IMAGE_EXTENSIONS:
                            errors.append(
                                f"{name}: 표지 형식은 webp, jpg, jpeg 또는 png여야 합니다"
                            )
                        elif not image.is_file() or image.is_symlink():
                            errors.append(
                                f"{name}: 참조한 표지 파일이 없거나 심볼릭 링크입니다: {decoded}"
                            )
                        elif not is_valid_image_file(image):
                            errors.append(
                                f"{relative_name(root, image)}: 확장자와 일치하는 유효한 사진 파일이 아닙니다"
                            )
        cover_alt = metadata.get("cover_alt")
        if not isinstance(cover_alt, str) or not cover_alt.strip():
            errors.append(f"{name}: cover를 지정하면 cover_alt 대체 텍스트가 필요합니다")
        cover_credit = metadata.get("cover_credit")
        pattern = ATTRIBUTION_TEXT_RE_EN if path_lang == "en" else ATTRIBUTION_TEXT_RE
        if not isinstance(cover_credit, str) or not pattern.fullmatch(cover_credit.strip()):
            errors.append(
                f"{name}: cover를 지정하면 cover_credit에 제작자·HTTPS 출처·라이선스를 표시해야 합니다"
            )
    elif metadata.get("cover_alt") is not None or metadata.get("cover_credit") is not None:
        errors.append(f"{name}: cover 없이 cover_alt 또는 cover_credit만 지정할 수 없습니다")

    body = markdown[frontmatter_match.end() :]
    for body_error in validate_series_body(body):
        errors.append(f"{name}: {body_error}")

    return errors


def validate_article(
    root: Path,
    article: Path,
    referenced_images: set[Path] | None = None,
    seen_slugs: dict[str, str] | None = None,
    article_series_refs: list[tuple[str, str, str, str, int]] | None = None,
) -> list[str]:
    errors: list[str] = []
    name = relative_name(root, article)
    path_match = ARTICLE_PATH_RE.fullmatch(name)
    if not path_match:
        return [f"{name}: 기사 경로 계약을 따르지 않습니다"]
    path_lang = path_match.group("lang") or "ko"
    if article.is_symlink():
        return [f"{name}: 기사 심볼릭 링크는 허용하지 않습니다"]
    if article.stat().st_size > MAX_MARKDOWN_BYTES:
        return [f"{name}: Markdown 크기가 {MAX_MARKDOWN_BYTES}바이트를 초과합니다"]

    try:
        markdown = article.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return [f"{name}: Markdown은 UTF-8이어야 합니다"]
    frontmatter_match = FRONTMATTER_RE.match(markdown)
    try:
        metadata = (
            yaml.safe_load(frontmatter_match.group(1)) if frontmatter_match else {}
        )
    except (yaml.YAMLError, ValueError):
        # 2026-13-01처럼 형식은 날짜지만 존재하지 않는 값은 PyYAML이 ValueError를 낸다.
        metadata = {}
        errors.append(f"{name}: front matter YAML이 올바르지 않습니다")
    slug_value = metadata.get("slug") if isinstance(metadata, dict) else None
    slug = slug_value if isinstance(slug_value, str) else ""
    required_strings = ("title", "topic", "summary", "generated_by", "model")
    if not isinstance(metadata, dict):
        errors.append(f"{name}: front matter는 mapping이어야 합니다")
    else:
        if path_lang == "en":
            if metadata.get("lang") != "en":
                errors.append(
                    f"{name}: 영어 기사(news/en/...)는 front matter lang: en이 필요합니다"
                )
        elif "lang" in metadata and metadata.get("lang") != "ko":
            errors.append(
                f"{name}: 한국어 기사의 front matter lang은 생략하거나 ko여야 합니다"
            )
        for field in required_strings:
            if not isinstance(metadata.get(field), str) or not metadata[field].strip():
                errors.append(f"{name}: front matter {field} 값이 필요합니다")
        topic = metadata.get("topic")
        if isinstance(topic, str) and not re.fullmatch(
            r"[a-z0-9가-힣][a-z0-9가-힣_-]*", topic
        ):
            errors.append(f"{name}: front matter topic 형식이 올바르지 않습니다")
        if isinstance(topic, str) and topic != path_match.group("topic"):
            errors.append(
                f"{name}: front matter topic과 news 하위 디렉터리가 일치하지 않습니다"
            )
        published_at = metadata.get("published_at")
        published: datetime | None = None
        try:
            published = (
                published_at
                if isinstance(published_at, datetime)
                else datetime.fromisoformat(published_at)
            )
            if published.tzinfo is None:
                raise ValueError
        except (TypeError, ValueError):
            errors.append(
                f"{name}: front matter published_at은 시간대가 있는 ISO 8601이어야 합니다"
            )
        if published and (
            published.year != int(path_match.group("year"))
            or published.month != int(path_match.group("month"))
        ):
            errors.append(
                f"{name}: published_at의 연월과 기사 경로의 연월이 일치하지 않습니다"
            )
        tags = metadata.get("tags")
        if tags is not None and (
            not isinstance(tags, list)
            or any(not isinstance(tag, str) or not tag.strip() for tag in tags)
        ):
            errors.append(f"{name}: front matter tags는 문자열 목록이어야 합니다")
        updated_at = metadata.get("updated_at")
        updated = aware_datetime(updated_at) if updated_at is not None else None
        if updated_at is not None and updated is None:
            errors.append(
                f"{name}: front matter updated_at은 시간대가 있는 ISO 8601이어야 합니다"
            )
        if published and updated and updated < published:
            errors.append(
                f"{name}: front matter updated_at은 published_at보다 앞설 수 없습니다"
            )
        if "tracking" in metadata:
            errors.extend(
                validate_tracking(name, metadata["tracking"], published, updated)
            )
        if "series" in metadata and metadata["series"] is not None:
            series_errors, series_ref = validate_article_series(name, metadata["series"])
            errors.extend(series_errors)
            if series_ref is not None and article_series_refs is not None:
                article_series_refs.append(
                    (name, path_lang, slug or path_match.group("slug"), series_ref[0], series_ref[1])
                )
    if slug != path_match.group("slug"):
        errors.append(f"{name}: front matter slug와 파일명이 일치하지 않습니다")
    elif seen_slugs is not None:
        slug_key = f"{path_lang}:{slug}"
        previous = seen_slugs.setdefault(slug_key, name)
        if previous != name:
            errors.append(f"{name}: slug가 {previous} 문서와 중복됩니다: {slug}")
    try:
        body = markdown[frontmatter_match.end() :] if frontmatter_match else markdown
        images = article_images(body, path_lang)
    except ValueError as error:
        return [*errors, f"{name}: {error}"]
    require_disclosure = (
        isinstance(metadata, dict) and metadata.get("generated_by") != "manual"
    )
    expected_heading = SOURCE_HEADING_BY_LANG[path_lang]
    expected_reviewed = REVIEWED_DISCLOSURE_BY_LANG[path_lang]
    if not has_source_footer(body, require_disclosure, path_lang):
        errors.append(
            f"{name}: ## {expected_heading} 섹션에 최소 1개의 HTTPS 원문 링크가 필요합니다"
        )
    elif (
        require_disclosure
        and metadata.get("generated_by") not in AUTO_GENERATORS
        and expected_reviewed not in body.replace("\r\n", "\n").replace("\r", "\n")
    ):
        errors.append(
            f"{name}: 데스크 발행 문서(generated_by: {metadata.get('generated_by')})는 "
            "검토 발행 고지를 사용해야 합니다"
        )

    for _alt, destination, raw_destination, attribution_valid in images:
        bracketed = raw_destination.startswith("<") and raw_destination.endswith(">")
        if (
            not bracketed and any(character.isspace() for character in raw_destination)
        ) or any(marker in destination for marker in ("?", "#")):
            errors.append(
                f"{name}: 사진 경로에 공백, 쿼리 또는 프래그먼트를 사용할 수 없습니다"
            )
            continue

        if re.search(r"%(?![0-9A-Fa-f]{2})", raw_destination) or re.search(
            r"%(?![0-9A-Fa-f]{2})", destination
        ):
            errors.append(f"{name}: 사진 경로의 percent encoding이 잘못됐습니다")
            continue
        try:
            decoded = unquote(destination, encoding="utf-8", errors="strict")
        except UnicodeDecodeError:
            errors.append(
                f"{name}: 사진 경로는 올바른 UTF-8 percent encoding을 사용해야 합니다"
            )
            continue
        if re.search(r"%(?![0-9A-Fa-f]{2})", decoded):
            errors.append(
                f"{name}: 정규화한 사진 경로의 percent encoding이 잘못됐습니다"
            )
            continue
        parts = decoded.split("/")
        if (
            len(parts) != 3
            or parts[:2] != [".", slug]
            or not parts[-1]
            or "\\" in decoded
            or "\0" in decoded
        ):
            errors.append(f"{name}: 사진 경로는 ./{slug}/<file> 형식이어야 합니다")
            continue
        image = article.parent / slug / parts[-1]
        if referenced_images is not None:
            referenced_images.add(image)
        if image.suffix.lower() not in ALLOWED_IMAGE_EXTENSIONS:
            errors.append(f"{name}: 사진 형식은 webp, jpg, jpeg 또는 png여야 합니다")
        elif not image.is_file() or image.is_symlink():
            errors.append(
                f"{name}: 참조한 사진 파일이 없거나 심볼릭 링크입니다: {decoded}"
            )
        elif not is_valid_image_file(image):
            errors.append(
                f"{relative_name(root, image)}: 확장자와 일치하는 유효한 사진 파일이 아닙니다"
            )
        if not attribution_valid:
            errors.append(
                f"{name}: 각 사진 바로 다음에 제작자·HTTPS 출처·라이선스를 표시해야 합니다"
            )

    return errors


def validate_repository(root: Path, base: Path | None = None) -> list[str]:
    errors: list[str] = []
    news = root / "news"
    if not news.is_dir() or news.is_symlink():
        return ["news 디렉터리가 없거나 심볼릭 링크입니다"]
    previously_published_images: set[Path] = set()
    if base:
        for base_dir in (base / "news", base / "series"):
            if base_dir.is_dir():
                for existing in base_dir.rglob("*"):
                    if (
                        existing.is_file()
                        and not existing.is_symlink()
                        and existing.suffix.lower() in ALLOWED_IMAGE_EXTENSIONS
                    ):
                        previously_published_images.add(existing.relative_to(base))

    for candidate in root.rglob("*"):
        relative = candidate.relative_to(root)
        if ".git" in relative.parts:
            continue
        is_stored_file = candidate.is_file() or candidate.is_symlink()
        media_type, _encoding = mimetypes.guess_type(candidate.name)
        image_format, unsafe_image = (
            inspect_image_content(candidate) if is_stored_file else (None, False)
        )
        if is_stored_file and is_video_file(candidate):
            errors.append(f"{relative.as_posix()}: 동영상 파일은 저장할 수 없습니다")
        if unsafe_image:
            errors.append(
                f"{relative.as_posix()}: 안전 제한을 초과한 크기의 사진은 저장할 수 없습니다"
            )
        elif (
            is_stored_file
            and (image_format or (media_type and media_type.startswith("image/")))
            and candidate.suffix.lower() not in ALLOWED_IMAGE_EXTENSIONS
        ):
            errors.append(
                f"{relative.as_posix()}: 사진 형식은 webp, jpg, jpeg 또는 png여야 합니다"
            )
        if (
            is_stored_file
            and not unsafe_image
            and candidate.suffix.lower() in ALLOWED_IMAGE_EXTENSIONS
            and not is_valid_image_file(candidate)
        ):
            errors.append(
                f"{relative.as_posix()}: 확장자와 일치하는 유효한 정적 사진 파일이 아닙니다"
            )

    referenced_images: set[Path] = set()
    seen_slugs: dict[str, str] = {}
    article_series_refs: list[tuple[str, str, str, str, int]] = []
    for article in news.rglob("*"):
        if article.suffix.lower() != ".md":
            continue
        if article.is_file() and not article.is_symlink():
            errors.extend(
                validate_article(
                    root,
                    article,
                    referenced_images,
                    seen_slugs,
                    article_series_refs,
                )
            )

    referenced_series_images: set[Path] = set()
    valid_series: dict[tuple[str, str], str] = {}
    series_dir = root / "series"
    if series_dir.is_symlink():
        errors.append("series 디렉터리는 심볼릭 링크일 수 없습니다")
    elif series_dir.exists() and not series_dir.is_dir():
        errors.append("series 경로는 디렉터리여야 합니다")
    elif series_dir.is_dir():
        for series_file in series_dir.rglob("*"):
            if series_file.suffix.lower() != ".md":
                continue
            if series_file.is_file() and not series_file.is_symlink():
                errors.extend(
                    validate_series_doc(
                        root,
                        series_file,
                        referenced_series_images,
                        valid_series,
                    )
                )
        for candidate in series_dir.rglob("*"):
            if candidate.is_symlink():
                errors.append(
                    f"{relative_name(root, candidate)}: 심볼릭 링크는 허용하지 않습니다"
                )
                continue
            if not candidate.is_file():
                continue
            suffix = candidate.suffix.lower()
            if suffix == ".md" or is_video_file(candidate):
                continue
            if suffix in ALLOWED_IMAGE_EXTENSIONS:
                media_parts = candidate.relative_to(series_dir).parts
                valid_media_depth = (
                    (len(media_parts) == 2 and media_parts[0] != "en")
                    or (
                        len(media_parts) == 3
                        and media_parts[0] == "en"
                        and media_parts[1] != "en"
                    )
                )
                if not valid_media_depth:
                    errors.append(
                        f"{relative_name(root, candidate)}: 표지 사진은 시리즈 slug와 같은 이름의 디렉터리 바로 아래에 저장해야 합니다"
                    )
                    continue
                if not is_valid_image_file(candidate):
                    errors.append(
                        f"{relative_name(root, candidate)}: 확장자와 일치하는 유효한 사진 파일이 아닙니다"
                    )
                series_doc = candidate.parent.parent / f"{candidate.parent.name}.md"
                if not series_doc.is_file():
                    errors.append(
                        f"{relative_name(root, candidate)}: 대응하는 시리즈 파일이 없습니다"
                    )
                elif (
                    candidate not in referenced_series_images
                    and candidate.relative_to(root) not in previously_published_images
                ):
                    errors.append(
                        f"{relative_name(root, candidate)}: 대응하는 시리즈에서 참조하지 않은 사진입니다"
                    )
            else:
                errors.append(
                    f"{relative_name(root, candidate)}: 시리즈 미디어 디렉터리에는 webp, jpg, jpeg 또는 png만 저장할 수 있습니다"
                )

    seen_series_parts: dict[tuple[str, str, int], str] = {}
    article_series_by_slug: dict[str, dict[str, tuple[str, int, str]]] = {}
    for article_name, article_lang, article_slug, series_slug, part in article_series_refs:
        if (article_lang, series_slug) not in valid_series:
            errors.append(
                f"{article_name}: 참조한 시리즈 문서가 없습니다: series/{'en/' if article_lang == 'en' else ''}{series_slug}.md"
            )
        part_key = (article_lang, series_slug, part)
        previous = seen_series_parts.setdefault(part_key, article_name)
        if previous != article_name:
            errors.append(
                f"{article_name}: 시리즈 '{series_slug}'의 {part}부가 {previous} 문서와 중복됩니다"
            )
        article_series_by_slug.setdefault(article_slug, {})[article_lang] = (
            series_slug,
            part,
            article_name,
        )
    for lang_map in article_series_by_slug.values():
        if "ko" in lang_map and "en" in lang_map:
            ko_slug, ko_part, _ko_name = lang_map["ko"]
            en_slug, en_part, en_name = lang_map["en"]
            if (ko_slug, ko_part) != (en_slug, en_part):
                errors.append(
                    f"{en_name}: 같은 slug의 한국어 기사와 series(slug/part)가 일치하지 않습니다"
                )

    for candidate in news.rglob("*"):
        if candidate.is_symlink():
            errors.append(
                f"{relative_name(root, candidate)}: 심볼릭 링크는 허용하지 않습니다"
            )
            continue
        if not candidate.is_file():
            continue
        suffix = candidate.suffix.lower()
        if suffix == ".md" or is_video_file(candidate):
            continue
        elif suffix in ALLOWED_IMAGE_EXTENSIONS:
            media_parts = candidate.relative_to(news).parts
            valid_media_depth = (
                (len(media_parts) == 5 and media_parts[0] != "en")
                or (
                    len(media_parts) == 6
                    and media_parts[0] == "en"
                    and media_parts[1] != "en"
                )
            )
            if not valid_media_depth:
                errors.append(
                    f"{relative_name(root, candidate)}: 사진은 기사 slug와 같은 이름의 디렉터리 바로 아래에 저장해야 합니다"
                )
                continue
            if not is_valid_image_file(candidate):
                errors.append(
                    f"{relative_name(root, candidate)}: 확장자와 일치하는 유효한 사진 파일이 아닙니다"
                )
            article = candidate.parent.parent / f"{candidate.parent.name}.md"
            if not article.is_file():
                errors.append(
                    f"{relative_name(root, candidate)}: 대응하는 기사 파일이 없습니다"
                )
            elif (
                candidate not in referenced_images
                and candidate.relative_to(root) not in previously_published_images
            ):
                errors.append(
                    f"{relative_name(root, candidate)}: 대응하는 기사에서 참조하지 않은 사진입니다"
                )
        else:
            errors.append(
                f"{relative_name(root, candidate)}: 기사 미디어 디렉터리에는 webp, jpg, jpeg 또는 png만 저장할 수 있습니다"
            )

    return list(dict.fromkeys(errors))


def validate_immutable_media(base: Path, candidate: Path) -> list[str]:
    errors: list[str] = []
    for base_dir in (base / "news", base / "series"):
        if not base_dir.is_dir():
            continue
        for existing in base_dir.rglob("*"):
            if not existing.is_file() or existing.is_symlink():
                continue
            if existing.suffix.lower() not in ALLOWED_IMAGE_EXTENSIONS:
                continue
            relative = existing.relative_to(base)
            proposed = candidate / relative
            if not proposed.is_file() or proposed.is_symlink():
                errors.append(f"{relative.as_posix()}: 발행된 사진은 삭제할 수 없습니다")
            elif not cmp(existing, proposed, shallow=False):
                errors.append(
                    f"{relative.as_posix()}: 발행된 사진은 같은 경로에서 덮어쓸 수 없습니다"
                )
    return errors


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve(strict=True)
    base = Path(sys.argv[2]).resolve(strict=True) if len(sys.argv) > 2 else None
    errors = validate_repository(root, base)
    if base:
        errors.extend(validate_immutable_media(base, root))
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1
    print("공개 콘텐츠 계약 검증을 통과했습니다.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
