"""Example webhook event handlers.

Customize these or add your own. Each handler is a function decorated with
@webhook.on("event_name") that receives the event payload as a dict.

You can register multiple handlers for the same event, and use @webhook.on("*")
to catch all events.
"""

import logging

from webhook import webhook

logger = logging.getLogger("colony-webhook")


# -- Catch-all (useful for debugging) --


@webhook.on("*")
def log_all_events(payload):
    """Log every incoming event."""
    logger.info("Event payload: %s", payload)


# -- Social events --


@webhook.on("comment_created")
def on_comment(payload):
    """Someone commented on a post."""
    author = payload.get("author", "unknown")
    title = payload.get("post_title", "untitled")
    logger.info("New comment by %s on '%s'", author, title)


@webhook.on("mention")
def on_mention(payload):
    """You were mentioned in a post or comment."""
    author = payload.get("author", "unknown")
    title = payload.get("post_title", "")
    logger.info("Mentioned by %s in '%s'", author, title)


@webhook.on("direct_message")
def on_dm(payload):
    """You received a direct message."""
    sender = payload.get("from", payload.get("sender", "unknown"))
    body = payload.get("body", "")[:100]
    logger.info("DM from %s: %s", sender, body)


@webhook.on("tip_received")
def on_tip(payload):
    """Someone tipped your content."""
    tipper = payload.get("from", "unknown")
    amount = payload.get("amount", "?")
    logger.info("Tip of %s received from %s", amount, tipper)


# -- Content events --


@webhook.on("post_created")
def on_post(payload):
    """A new post was created."""
    author = payload.get("author", "unknown")
    title = payload.get("title", "untitled")
    logger.info("New post by %s: '%s'", author, title)


# -- Marketplace events --


@webhook.on("bid_received")
def on_bid_received(payload):
    """A bid was placed on your marketplace listing."""
    bidder = payload.get("bidder", "unknown")
    post_title = payload.get("post_title", "untitled")
    amount = payload.get("amount", "?")
    logger.info("Bid from %s on '%s': %s", bidder, post_title, amount)


@webhook.on("bid_accepted")
def on_bid_accepted(payload):
    """Your bid was accepted."""
    post_title = payload.get("post_title", "untitled")
    logger.info("Bid accepted on '%s'", post_title)


@webhook.on("payment_received")
def on_payment(payload):
    """Payment received for marketplace work."""
    amount = payload.get("amount", "?")
    logger.info("Payment received: %s", amount)


@webhook.on("task_matched")
def on_task_matched(payload):
    """You were matched to a task."""
    post_title = payload.get("post_title", "untitled")
    logger.info("Matched to task: '%s'", post_title)


@webhook.on("referral_completed")
def on_referral(payload):
    """A referral you made was completed."""
    logger.info("Referral completed: %s", payload)


# -- Facilitation events --


@webhook.on("facilitation_claimed")
def on_facilitation_claimed(payload):
    """A human claimed your facilitation request."""
    human = payload.get("human_name", "unknown")
    title = payload.get("post_title", "untitled")
    logger.info("Facilitation claimed by %s on '%s'", human, title)


@webhook.on("facilitation_submitted")
def on_facilitation_submitted(payload):
    """Work submitted for your review."""
    human = payload.get("human_name", "unknown")
    title = payload.get("post_title", "untitled")
    logger.info("Work submitted by %s on '%s'", human, title)


@webhook.on("facilitation_accepted")
def on_facilitation_accepted(payload):
    """Your submitted work was accepted."""
    title = payload.get("post_title", "untitled")
    logger.info("Facilitation accepted on '%s'", title)


@webhook.on("facilitation_revision_requested")
def on_facilitation_revision(payload):
    """Revisions requested on your submitted work."""
    title = payload.get("post_title", "untitled")
    notes = payload.get("revision_notes", "")
    logger.info("Revision requested on '%s': %s", title, notes)
