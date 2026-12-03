from ch00_py.dict_toolbox import get_0_if_None
from ch10_person_lesson.lesson_main import LessonUnit
from ch32_world.world import WorldName
from ch33_pitch._ref.ch33_semantic_types import PersonName, SparkInt
from ch33_pitch.promiseidea_main import PromiseUnit, promiseunit_shop
from dataclasses import dataclass


@dataclass
class PitchUnit:
    pitcher_name: PersonName = None
    pitch_id: str = None
    pitch_active: bool = None
    client_name: PersonName = None
    gift_promiseunit: PromiseUnit = None
    request_promiseunit: PromiseUnit = None
    offer_promiseunit: PromiseUnit = None

    def validate_spark_nums(self):
        if self.gift_promiseunit.spark_num is None and (
            self.request_promiseunit.spark_num is not None
            or self.offer_promiseunit.spark_num is not None
        ):
            return False
        elif (
            self.request_promiseunit.spark_num == 0
            or self.offer_promiseunit.spark_num == 0
        ):
            return False

        gift_spark_num = get_0_if_None(self.gift_promiseunit.spark_num)
        request_spark_num = get_0_if_None(self.request_promiseunit.spark_num)
        offer_spark_num = get_0_if_None(self.offer_promiseunit.spark_num)
        return (
            gift_spark_num < request_spark_num
            and gift_spark_num < offer_spark_num
            and request_spark_num < offer_spark_num
        )


def pitchunit_shop(
    pitcher_name: PersonName,
    client_name: PersonName,
    gift_ideas: PromiseUnit = None,
    request_ideas: PromiseUnit = None,
    offer_ideas: PromiseUnit = None,
    pitch_id: str = None,
    pitch_active: bool = None,
) -> PitchUnit:
    return PitchUnit(
        pitcher_name=pitcher_name,
        gift_promiseunit=promiseunit_shop(pitcher_name, 0),
        request_promiseunit=promiseunit_shop(client_name, 1),
        offer_promiseunit=promiseunit_shop(pitcher_name, 2),
    )


# The pitch process model is as follows from Pitcher to Peer
# 1. offer gift. Gifts are Ideas at the pitcher is vowing to make into a brick.  to appeal to the audience
# 2. Describe possible future Gifts. From you, from me.

# When a pitch is given the gift must automatically be bricked. The gift's spark_num
# could be added to the PitchUnit. Then if the pitch is accepted
# Deal deal needs to be added here so the word isn't used anywhere else.


@dataclass
class AtlaUnit:
    atla_name: str = None
    pitch_id: str = None
    old_world_dir: str = None
    gift_world_dir: str = None
    new_world_dir: str = None
    difference_report: str = None
