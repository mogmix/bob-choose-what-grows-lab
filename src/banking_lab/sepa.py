from defusedxml.ElementTree import fromstring


def parse_sepa_message_id(xml: str) -> str | None:
    document = fromstring(xml, forbid_dtd=True)
    return document.findtext("{*}CstmrCdtTrfInit/{*}GrpHdr/{*}MsgId")
