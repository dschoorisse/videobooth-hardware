#pragma once
#include <array>
#include <cstdint>

namespace esphome::downlight_sk9822 {

// Keep the five-bit current setting independent of ESPHome's PWM dimming.
template<int COUNT> struct Frame {
  static_assert(COUNT >= 60);
  static constexpr uint8_t MAX_CODE = 20;
  // Two clock edges per bit. A chain needs at least COUNT - 1 edges after its last pixel.
  static constexpr int END_BYTES = (COUNT - 1 + 15) / 16;
  std::array<uint8_t, 4 + COUNT * 4 + END_BYTES> bytes{};

  explicit Frame(uint8_t code) {
    const uint8_t header = 0xE0 | (code > MAX_CODE ? MAX_CODE : code);
    for (int i = 0; i < COUNT; ++i)
      bytes[4 + i * 4] = header;
    // Keep the original OPSCO single-board trailer. For longer chains clock out zeros (Pololu).
    if constexpr (COUNT == 60)
      for (int i = 0; i < END_BYTES; ++i)
        bytes[4 + COUNT * 4 + i] = 0xFF;
  }

  uint8_t *colors() { return bytes.data() + 5; }  // B, G, R, next header
};

}  // namespace esphome::downlight_sk9822
