from project import load_documents 
def test_load_documents(tmp_path):
    test_file = tmp_path / "test.txt"
    test_file.write_text("hello world")
    result = load_documents(str(tmp_path))
    assert "hello world" in result
from project import chunk_text
def test_chunk_text():
    text = "hello world"
    chunks = chunk_text(text, chunk_size=5)
    assert chunks == ["hello", " worl", "d"]


