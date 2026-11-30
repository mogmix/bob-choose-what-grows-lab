from banking_lab.sepa import parse_sepa_message_id


def test_reads_sepa_message_id():
    xml = (
        "<Document><CstmrCdtTrfInit><GrpHdr><MsgId>MSG-123</MsgId></GrpHdr>"
        "</CstmrCdtTrfInit></Document>"
    )
    assert parse_sepa_message_id(xml) == "MSG-123"
