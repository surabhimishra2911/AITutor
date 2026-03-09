using AITutor.Web.Components;
using AITutor.Shared.Services;
using AITutor.Web.Services;

var builder = WebApplication.CreateBuilder(args);

// Add services to the container.
builder.Services.AddRazorComponents()
    .AddInteractiveServerComponents();

// Add device-specific services used by the AITutor.Shared project
builder.Services.AddSingleton<IDeviceService, DeviceService>();
builder.Services.AddSingleton<IFormFactor, FormFactor>();

// Networking Configuration
string baseUrl = "http://localhost:5050";
builder.Services.AddScoped(_ => new HttpClient { BaseAddress = new Uri(baseUrl) });
builder.Services.AddScoped<ApiService>();
builder.Services.AddScoped<AppState>();

var app = builder.Build();

// Configure the HTTP request pipeline.
if (!app.Environment.IsDevelopment())
{
    app.UseExceptionHandler("/Error", createScopeForErrors: true);
    // The default HSTS value is 30 days. You may want to change this for production scenarios, see https://aka.ms/aspnetcore-hsts.
    app.UseHsts();
}

app.UseHttpsRedirection();

app.UseStaticFiles();
app.UseAntiforgery();

app.MapRazorComponents<App>()
    .AddInteractiveServerRenderMode()
    .AddAdditionalAssemblies(typeof(AITutor.Shared._Imports).Assembly);

app.Run();