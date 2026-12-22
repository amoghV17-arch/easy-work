from easywork.capture.devices import list_devices


def test_enumeration_handles_zero_one_and_many_devices_without_camera_access() -> None:
    assert list_devices(lambda: "") == []
    one = '{"Class":"Camera","FriendlyName":"Webcam","InstanceId":"ID1"}'
    assert list_devices(lambda: one) == [{
        "name": "Webcam", "instance_id": "ID1", "device_class": "Camera",
    }]
    two = ('[{"Class":"Camera","FriendlyName":"A","InstanceId":"1"},'
           '{"Class":"Image","FriendlyName":null,"InstanceId":"2"}]')
    assert [item["name"] for item in list_devices(lambda: two)] == ["A", "Unknown device"]
