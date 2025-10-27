import time
import io


def parse_timestamp(t):
    """Parses a string containing a timestamp.

    Args:
        t (str): A string containing a timestamp.

    Returns:
        time.struct_time: A timestamp.
    """
    return time.strptime(t, '%Y-%m-%dT%H:%M:%SZ')


def read_in_chunks(stream, chunk_size):
    while True:
        data = stream.read(chunk_size)
        if not data:
            break
        yield io.BytesIO(data)
