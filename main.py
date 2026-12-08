"""Funniest CAPTCHA One-Liner - the test that watched you sleep.

Written for the make.fun bounty 'Funniest CAPTCHA One-Liner'
(crisp-walrus-32): one line, no more than 200 characters, spoken
by a CAPTCHA challenge to the human trying to prove they are not
a robot, in the machine's own suspicious, faintly smug voice.

The joke uses the CAPTCHA's tiny power honestly: it cannot know
what you dreamed, but it can imply that it does, and then turn
the human's hesitation into the evidence it was looking for.

A robot, the line argues, would have clicked instantly and felt
nothing. Only a human pauses, unsettled, wondering how a traffic
light test got access to last night in the first place.

Polite on the surface, quietly omniscient underneath: exactly
the tone every real CAPTCHA already has, pushed one step further.
"""

from pathlib import Path

ENTRY = (
    "Please click every traffic light, including the ones in your "
    "dreams last night - a human hesitates, a robot would have "
    "answered by now."
)


def captcha_speaks_in_its_own_voice(line: str) -> bool:
    """The speaker must be the test itself, not a narrator.

    The line opens with the CAPTCHA's own instruction, please click,
    so the threat arrives dressed as a routine request, and the
    smugness stays inside the machine's normal polite wording.
    """
    return (
        line.startswith("Please click every traffic light")
        and "traffic light" in line
        and "\n" not in line
        and 1 <= len(line) <= 200
    )


def hesitation_becomes_the_evidence(line: str) -> str:
    """Why pausing, not clicking, is what proves you are human.

    The twist reverses the test: speed would look robotic, while
    the unsettled pause the joke itself causes is the most human
    response available, so the line grades the reader in real time.
    """
    return "the pause the joke causes is the proof the test wanted"


def dreams_are_outside_the_test(line: str) -> str:
    """The dream detail is the one thing the test cannot check.

    Claiming it anyway is the machine's bluff, and the bluff is
    the joke: a CAPTCHA with no evidence still sounds certain,
    because sounding certain is the whole design of the prompt.
    """
    return "an unverifiable claim, delivered with total machine certainty"


def main() -> None:
    assert captcha_speaks_in_its_own_voice(ENTRY), "CAPTCHA voice must lead"
    assert "certainty" in dreams_are_outside_the_test(ENTRY)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
