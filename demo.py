from workflow import Source, run


def lookup(question):
    if "改期" in question:
        return Source("预约指南", "请在预约详情里选择新时段。")
    return None


def quote(question, source):
    return source.excerpt


def exact(text, source):
    return text == source.excerpt


if __name__ == "__main__":
    for q in ("如何改期？", "能否开票？"):
        result = run(q, lookup, quote, exact)
        print(
            " · ".join(s for s in (q, result.status, result.source, result.draft) if s)
        )
