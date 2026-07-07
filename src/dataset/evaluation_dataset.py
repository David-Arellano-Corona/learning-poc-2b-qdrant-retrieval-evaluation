from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class QADocument:
    id: str
    text: str
    category: str
    client_id: str
    channel: str
    call_type: str
    priority: str


@dataclass(frozen=True)
class EvaluationQuery:
    id: str
    text: str
    relevant_document_ids: list[str]
    metadata_filter: Optional[dict] = None


def get_documents() -> list[QADocument]:
    return [
        QADocument(
            id="doc_001",
            text="El cliente indica que recibió un cargo duplicado en su tarjeta y solicita aclaración.",
            category="billing_issue",
            client_id="retail_mx",
            channel="voice_bot",
            call_type="inbound",
            priority="high",
        ),
        QADocument(
            id="doc_002",
            text="La persona comenta que no reconoce el número y que no tiene relación con la empresa.",
            category="wrong_number",
            client_id="retail_mx",
            channel="agent",
            call_type="outbound",
            priority="medium",
        ),
        QADocument(
            id="doc_003",
            text="El cliente está molesto porque el pedido no llegó en la fecha prometida.",
            category="angry_customer",
            client_id="retail_mx",
            channel="agent",
            call_type="inbound",
            priority="high",
        ),
        QADocument(
            id="doc_004",
            text="La llamada se corta antes de que el bot pueda validar la identidad del cliente.",
            category="call_error",
            client_id="retail_mx",
            channel="voice_bot",
            call_type="inbound",
            priority="medium",
        ),
        QADocument(
            id="doc_005",
            text="El bot no se presenta correctamente al inicio de la llamada y el cliente pregunta quién llama.",
            category="bot_presentation_error",
            client_id="retail_mx",
            channel="voice_bot",
            call_type="outbound",
            priority="high",
        ),
        QADocument(
            id="doc_006",
            text="La llamada termina en buzón de voz inteligente después de varios tonos sin respuesta.",
            category="smart_voicemail",
            client_id="retail_mx",
            channel="voice_bot",
            call_type="outbound",
            priority="low",
        ),
        QADocument(
            id="doc_007",
            text="El cliente confirma que realizará el pago mañana y acepta el acuerdo.",
            category="successful_call",
            client_id="retail_mx",
            channel="agent",
            call_type="outbound",
            priority="low",
        ),
        QADocument(
            id="doc_008",
            text="El audio presenta ruido fuerte y partes de la transcripción son incomprensibles.",
            category="stt_quality_issue",
            client_id="retail_mx",
            channel="agent",
            call_type="inbound",
            priority="medium",
        ),
        QADocument(
            id="doc_009",
            text="El usuario reporta que le cobraron dos veces por la misma compra en línea.",
            category="billing_issue",
            client_id="retail_mx",
            channel="agent",
            call_type="inbound",
            priority="high",
        ),
        QADocument(
            id="doc_010",
            text="La persona contesta y dice que ese teléfono pertenece a otra empresa.",
            category="wrong_number",
            client_id="retail_mx",
            channel="voice_bot",
            call_type="outbound",
            priority="medium",
        ),
        QADocument(
            id="doc_011",
            text="El cliente reclama con tono agresivo porque no le resolvieron su devolución.",
            category="angry_customer",
            client_id="retail_mx",
            channel="agent",
            call_type="inbound",
            priority="high",
        ),
        QADocument(
            id="doc_012",
            text="El bot inicia la conversación sin identificarse ni mencionar el motivo de la llamada.",
            category="bot_presentation_error",
            client_id="retail_mx",
            channel="voice_bot",
            call_type="outbound",
            priority="high",
        ),
    ]


def get_queries() -> list[EvaluationQuery]:
    return [
        EvaluationQuery(
            id="q_001",
            text="cliente reporta cobro doble o cargo duplicado",
            relevant_document_ids=["doc_001", "doc_009"],
        ),
        EvaluationQuery(
            id="q_002",
            text="la persona dice que es número equivocado",
            relevant_document_ids=["doc_002", "doc_010"],
        ),
        EvaluationQuery(
            id="q_003",
            text="cliente molesto por problema no resuelto",
            relevant_document_ids=["doc_003", "doc_011"],
        ),
        EvaluationQuery(
            id="q_004",
            text="el bot no se presenta al inicio de la llamada",
            relevant_document_ids=["doc_005", "doc_012"],
            metadata_filter={
                "channel": "voice_bot",
                "call_type": "outbound",
            },
        ),
        EvaluationQuery(
            id="q_005",
            text="llamada termina en buzón de voz",
            relevant_document_ids=["doc_006"],
            metadata_filter={
                "channel": "voice_bot",
                "call_type": "outbound",
            },
        ),
    ]