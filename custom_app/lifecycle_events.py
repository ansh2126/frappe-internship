import frappe


def log_event(event, doc):
    logger = frappe.logger("lifecycle_events")
    logger.setLevel("INFO")
    logger.info(
        f"Lifecycle Event: {event} | Document: {doc.name}"
    )


def log_validate(doc, method=None):
    log_event("validate", doc)


def log_before_save(doc, method=None):
    log_event("before_save", doc)


def log_before_submit(doc, method=None):
    log_event("before_submit", doc)


def log_on_submit(doc, method=None):
    log_event("on_submit", doc)


def log_before_cancel(doc, method=None):
    log_event("before_cancel", doc)


def log_on_cancel(doc, method=None):
    log_event("on_cancel", doc)
