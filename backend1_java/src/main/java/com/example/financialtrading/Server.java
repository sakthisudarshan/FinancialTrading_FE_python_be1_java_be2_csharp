package com.example.financialtrading;

import com.sun.net.httpserver.HttpServer;
import com.sun.net.httpserver.HttpHandler;
import com.sun.net.httpserver.HttpExchange;

import java.io.IOException;
import java.io.OutputStream;
import java.net.InetSocketAddress;

public class Server {
    public static void main(String[] args) throws IOException {
        int port = 8080;
        HttpServer server = HttpServer.create(new InetSocketAddress(port), 0);
        
        server.createContext("/api/backend1", new HttpHandler() {
            @Override
            public void handle(HttpExchange exchange) throws IOException {
                exchange.getResponseHeaders().set("Access-Control-Allow-Origin", "*");
                exchange.getResponseHeaders().set("Content-Type", "application/json");
                String response = "{\"domain\": \"FinancialTrading\", \"role\": \"backend1\", \"lang\": \"Java 21\", \"status\": \"ACTIVE\", \"metrics\": {\"throughput_tps\": 14200, \"latency_ms\": 1.2, \"risk_exposure\": \"0.042\"}}";
                byte[] bytes = response.getBytes("UTF-8");
                exchange.sendResponseHeaders(200, bytes.length);
                OutputStream os = exchange.getResponseBody();
                os.write(bytes);
                os.close();
            }
        });

        server.setExecutor(null);
        System.out.println("Java 21 Backend 1 listening on http://localhost:" + port + "/api/backend1");
        server.start();
    }
}
