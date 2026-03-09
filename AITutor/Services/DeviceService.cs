using AITutor.Shared.Services;

namespace AITutor.Services;

public class DeviceService : IDeviceService
{
    public string GetDeviceId()
    {
        var deviceId = Microsoft.Maui.Storage.Preferences.Get("DeviceId", "");
        if (string.IsNullOrEmpty(deviceId))
        {
            deviceId = Guid.NewGuid().ToString();
            Microsoft.Maui.Storage.Preferences.Set("DeviceId", deviceId);
        }
        return deviceId;
    }
}
