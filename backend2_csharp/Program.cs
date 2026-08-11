using Microsoft.AspNetCore.Builder;
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;

var builder = WebApplication.CreateBuilder(args);
builder.Services.AddCors(options =>
{
    options.AddDefaultPolicy(policy =>
    {
        policy.AllowAnyOrigin().AllowAnyHeader().AllowAnyMethod();
    });
});

var app = builder.Build();
app.UseCors();

app.MapGet("/api/backend2", () => new { 
    domain = "FinancialTrading", 
    role = "backend2", 
    lang = "C# net8.0",
    status = "ACTIVE",
    quant_engine = "Stochastic Monte Carlo Risk Model",
    var_confidence = "99.5%",
    var_usd = 124500.00
});

app.Run("http://localhost:5002");
