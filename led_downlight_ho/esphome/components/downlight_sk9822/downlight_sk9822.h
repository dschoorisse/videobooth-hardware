#pragma once

#include "esphome/components/light/addressable_light.h"
#include "esphome/components/spi/spi.h"
#include "frame.h"

namespace esphome::downlight_sk9822 {

template<int COUNT> class Downlight final : public light::AddressableLight,
                        public spi::SPIDevice<spi::BIT_ORDER_MSB_FIRST, spi::CLOCK_POLARITY_HIGH,
                                              spi::CLOCK_PHASE_TRAILING, spi::DATA_RATE_1MHZ> {
 public:
  explicit Downlight(uint8_t code) : frame_(code) { this->accessor_ = &pixels_; }

  float get_setup_priority() const override { return setup_priority::IO; }
  int32_t size() const override { return COUNT; }
  light::LightTraits get_traits() override {
    light::LightTraits traits;
    traits.set_supported_color_modes({light::ColorMode::RGB});
    return traits;
  }
  void clear_effect_data() override { effects_.fill(0); }
  void setup() override {
    this->spi_setup();
    transmit_();
  }
  void write_state(light::LightState *) override { transmit_(); }

 protected:
  Frame<COUNT> frame_;
  std::array<uint8_t, COUNT> effects_{};
  light::CorrectedBufferColorAccessor pixels_{
      frame_.colors(), effects_.data(), {2, 1, 0, light::ChannelColors::RESERVED_WHITE}, &this->correction_};

  void transmit_() {
    this->enable();
    this->write_array(frame_.bytes.data(), frame_.bytes.size());
    this->disable();
  }
};

}  // namespace esphome::downlight_sk9822
