from sentinel.collectors.ssh import classify_ssh_message

def test_failed_password():
    assert classify_ssh_message("Failed password for root") == 'failed'


def test_successful_publickey():
    assert classify_ssh_message("Accepted publickey for smertzlab") == 'success'


def test_unrelated_message():
    assert classify_ssh_message("Connection closed by 192.0.2.30") is None


def test_misleading_accepted_message():
    assert classify_ssh_message("User reported: Accepted connection was actually denied") is None


def test_successful_password():
    assert classify_ssh_message("Accepted password for testuser from 192.0.2.30") == 'success'
