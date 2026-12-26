import esphome.codegen as cg
import esphome.config_validation as cv
from esphome.components import light, spi
from esphome.const import CONF_NUM_LEDS, CONF_OUTPUT_ID

DEPENDENCIES = ["spi"]
CONF_GAIN = "current_code"
module = cg.esphome_ns.namespace("downlight_sk9822")
Downlight = module.class_("Downlight", light.AddressableLight, spi.SPIDevice)

CONFIG_SCHEMA = light.ADDRESSABLE_LIGHT_SCHEMA.extend(
    {
        cv.GenerateID(CONF_OUTPUT_ID): cv.declare_id(Downlight),
        cv.Optional(CONF_NUM_LEDS, default=60): cv.int_range(min=60, max=1024),
        cv.Optional(CONF_GAIN, default=5): cv.int_range(min=1, max=20),
    }
).extend(spi.spi_device_schema(False, "500kHz"))


async def to_code(config):
    count = cg.TemplateArguments(config[CONF_NUM_LEDS])
    lamp = cg.new_Pvariable(config[CONF_OUTPUT_ID], count, config[CONF_GAIN])
    await light.register_light(lamp, config)
    await spi.register_spi_device(lamp, config)
    await cg.register_component(lamp, config)
