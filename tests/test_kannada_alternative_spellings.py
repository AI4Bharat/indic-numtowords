import pytest

from indic_numtowords import num2words


@pytest.mark.parametrize(
    "number, expected",
    [
        (1004, "ಒಂದು ಸಾವಿರದ ನಾಲ್ಕು"),
        (1007, "ಒಂದು ಸಾವಿರದ ಏಳು"),
        (2007, "ಎರಡು ಸಾವಿರದ ಏಳು"),
        (50004, "ಐವತ್ತು ಸಾವಿರದ ನಾಲ್ಕು"),
        (100007, "ಒಂದು ಲಕ್ಷದ ಏಳು"),
    ],
)
def test_last_digit_is_said_once(number, expected):
    assert num2words(number, lang="kn") == expected


def test_alternative_spellings_are_separate_variations():
    variations = num2words(1004, lang="kn", variations=True)
    for four in ("ನಾಲ್ಕು", "ನಾಕು", "ನಾಲಕ್ಕು"):
        assert f"ಒಂದು ಸಾವಿರದ {four}" in variations
