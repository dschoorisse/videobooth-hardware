#include <cassert>
#include "components/downlight_sk9822/frame.h"

template<int N> void check_frame() {
  using esphome::downlight_sk9822::Frame;
  for (int code : {1, 5, 16, 20, 21, 31, 255}) {
    Frame<N> frame(static_cast<uint8_t>(code));
    constexpr int trailer = (N + 14) / 16;
    assert(frame.bytes.size() == 4 + 4*N + trailer);
    for (int i = 0; i < N; i++) {
      auto *bgr = frame.colors() + 4 * i;
      assert(bgr[0] == 0 && bgr[1] == 0 && bgr[2] == 0);
      bgr[0] = static_cast<uint8_t>(i);
      bgr[1] = 0x22;
      bgr[2] = 0x33;
    }
    for (int i = 0; i < 4; i++)
      assert(frame.bytes[i] == 0);
    for (int i = 0; i < trailer; i++)
      assert(frame.bytes[4 + 4*N + i] == (N == 60 ? 0xff : 0));
    for (int i = 0; i < N; i++) {
      const auto *p = frame.bytes.data() + 4 + 4 * i;
      assert(p[0] == (0xe0 | (code > 20 ? 20 : code)));
      assert(p[1] == static_cast<uint8_t>(i) && p[2] == 0x22 && p[3] == 0x33);
    }
  }
}

int main() {
  using esphome::downlight_sk9822::Frame;
  static_assert(Frame<60>::END_BYTES == 4 && Frame<120>::END_BYTES == 8);
  check_frame<60>();
  check_frame<61>();
  check_frame<65>();
  check_frame<66>();
  check_frame<120>();
  check_frame<1024>();
}
