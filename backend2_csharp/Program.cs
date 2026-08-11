using Microsoft.AspNetCore.Builder;
var builder = WebApplication.CreateBuilder(args);
var app = builder.Build();
app.MapGet("/api/backend2", () => new { domain = "FinancialTrading", role = "backend2", lang = "C# net8.0" });
app.Run();
