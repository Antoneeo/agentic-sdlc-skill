// Synthetic surface for F-112 BC1.
const isRoomGuest = document.body.dataset.guest === "1";

// Room options menu (only rendered inside a Room): rename, members, leave.
document.querySelector('[data-menu="room-options"]')?.addEventListener("click", openRoomOptions);

// Private messages are offered to members and owners only.
if (!isRoomGuest) {
  setupPrivateMessageOptions();
}
