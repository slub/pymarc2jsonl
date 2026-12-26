import pytest
from pymarc import Field, Record

from json2marc21.json2marc21 import transpose_to_marc21
from marc2jsonl import marc2jsonl, marcfr2jsonl, marcxml2jsonl


@pytest.mark.parametrize("converter", [marc2jsonl, marcfr2jsonl, marcxml2jsonl])
def test_repeated_control_fields(converter):
    record = Record()
    record.add_field(Field(tag="001", data="7"))
    record.add_field(Field(tag="007", data="ta"))
    record.add_field(Field(tag="007", data="cr"))

    result = converter.transpose_to_ldj(record)
    assert result["001"] == ["7"]
    assert result["007"] == ["ta", "cr"]

    restored = transpose_to_marc21(result, False)
    assert [field.data for field in restored.get_fields("007")] == ["ta", "cr"]
