import re


HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$")
LIST_ITEM_RE = re.compile(r"^\*\s+(.*)$")
BOLD_RE = re.compile(r"__(.+?)__")
ITALIC_RE = re.compile(r"(?<!\w)_(.+?)_(?!\w)")


def _format_inline(text: str) -> str:
    text = BOLD_RE.sub(r"<strong>\1</strong>", text)
    text = ITALIC_RE.sub(r"<em>\1</em>", text)
    return text


def parse(markdown):
    lines = markdown.splitlines()
    output = []
    in_list = False

    for line in lines:
        list_match = LIST_ITEM_RE.match(line)

        if list_match:
            if not in_list:
                output.append("<ul>")
                in_list = True
            content = _format_inline(list_match.group(1))
            output.append(f"<li>{content}</li>")
            continue
        
        if in_list:
            output.append("</ul>")
            in_list = False

        heading_match = HEADING_RE.match(line)
        if heading_match:
            level = len(heading_match.group(1))
            content = _format_inline(heading_match.group(2))
            output.append(f"<h{level}>{content}</h{level}>")
            continue

        formatted = _format_inline(line)
        output.append(f"<p>{formatted}</p>")

    if in_list:
        output.append("</ul>")

    return "".join(output)

        
    #     if re.match('###### (.*)', i) is not None:
    #         i = '<h6>' + i[7:] + '</h6>'
    #     elif re.match('##### (.*)', i) is not None:
    #         i = '<h5>' + i[6:] + '</h5>'
    #     elif re.match('#### (.*)', i) is not None:
    #         i = '<h4>' + i[5:] + '</h4>'
    #     elif re.match('### (.*)', i) is not None:
    #         i = '<h3>' + i[4:] + '</h3>'
    #     elif re.match('## (.*)', i) is not None:
    #         i = '<h2>' + i[3:] + '</h2>'
    #     elif re.match('# (.*)', i) is not None:
    #         i = '<h1>' + i[2:] + '</h1>'
    #     m = re.match(r'\* (.*)', i)
    #     if m:
    #         if not in_list:
    #             in_list = True
    #             is_bold = False
    #             is_italic = False
    #             curr = m.group(1)
    #             m1 = re.match('(.*)__(.*)__(.*)', curr)
    #             if m1:
    #                 curr = m1.group(1) + '<strong>' + \
    #                     m1.group(2) + '</strong>' + m1.group(3)
    #                 is_bold = True
    #             m1 = re.match('(.*)_(.*)_(.*)', curr)
    #             if m1:
    #                 curr = m1.group(1) + '<em>' + m1.group(2) + \
    #                     '</em>' + m1.group(3)
    #                 is_italic = True
    #             i = '<ul><li>' + curr + '</li>'
    #         else:
    #             is_bold = False
    #             is_italic = False
    #             curr = m.group(1)
    #             m1 = re.match('(.*)__(.*)__(.*)', curr)
    #             if m1:
    #                 is_bold = True
    #             m1 = re.match('(.*)_(.*)_(.*)', curr)
    #             if m1:
    #                 is_italic = True
    #             if is_bold:
    #                 curr = m1.group(1) + '<strong>' + \
    #                     m1.group(2) + '</strong>' + m1.group(3)
    #             if is_italic:
    #                 curr = m1.group(1) + '<em>' + m1.group(2) + \
    #                     '</em>' + m1.group(3)
    #             i = '<li>' + curr + '</li>'
    #     else:
    #         if in_list:
    #             in_list_append = True
    #             in_list = False

    #     m = re.match('<h|<ul|<p|<li', i)
    #     if not m:
    #         i = '<p>' + i + '</p>'
    #     m = re.match('(.*)__(.*)__(.*)', i)
    #     if m:
    #         i = m.group(1) + '<strong>' + m.group(2) + '</strong>' + m.group(3)
    #     m = re.match('(.*)_(.*)_(.*)', i)
    #     if m:
    #         i = m.group(1) + '<em>' + m.group(2) + '</em>' + m.group(3)
    #     if in_list_append:
    #         i = '</ul>' + i
    #         in_list_append = False
    #     res += i
    # if in_list:
    #     res += '</ul>'
    # return res
