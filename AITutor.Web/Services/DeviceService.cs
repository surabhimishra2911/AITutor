using AITutor.Shared.Services;

namespace AITutor.Web.Services;

public class DeviceService : IDeviceService
{
    private string _deviceId = "web-test-device-id";

    public string GetDeviceId()
    {
        // For web demo, use a fixed ID or implement cookie-based persistence if needed.
        return _deviceId;
    }
}
