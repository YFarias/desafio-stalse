import enum

class TicketType(enum.Enum): 
    TECHNICAL_ISSUE = "technical_issue"
    BILLING_INQUIRY = "billing_inquiry"
    CANCELLATION_REQUEST = "cancellation_request"
    PRODUCT_INQUIRY = "product_inquiry"
    REFUND_REQUEST = "refund_request"