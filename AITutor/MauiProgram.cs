using Microsoft.Extensions.Logging;
using AITutor.Shared.Services;
using AITutor.Services;

namespace AITutor;

public static class MauiProgram
{
    public static MauiApp CreateMauiApp()
    {
        var builder = MauiApp.CreateBuilder();
        builder
            .UseMauiApp<App>()
            .ConfigureFonts(fonts => { fonts.AddFont("OpenSans-Regular.ttf", "OpenSansRegular"); });

        // Networking Configuration
        string baseUrl = "http://10.10.9.125:5050";


        builder.Services.AddScoped(_ => new HttpClient { BaseAddress = new Uri(baseUrl) });
        builder.Services.AddSingleton<IDeviceService, DeviceService>();
        builder.Services.AddSingleton<IFormFactor, AITutor.Services.FormFactor>();
        builder.Services.AddSingleton<ApiService>();


        builder.Services.AddSingleton<AppState>();

        builder.Services.AddMauiBlazorWebView();


#if DEBUG
        builder.Services.AddBlazorWebViewDeveloperTools();
        builder.Logging.AddDebug();
#endif

        return builder.Build();
    }
}
