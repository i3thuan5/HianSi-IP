# HianSi-IP

意傳科技 IP 查詢服務：<https://ip.ithuan.tw>

使用者拍開網頁，就看會著家己ê對外 IP，通傳hōo意傳科技ê人員設定防火牆。

- Kan-na 用 nginx，無後端程式、無資料庫。
- IP 是 nginx 用 SSI 寫入去`html/index.html`。
- 服務khǹg tī [ZuGi](https://github.com/i3thuan5/ZuGi)（nginx-proxy）後壁，kah 仝主機ê其他服務看著ê IP 相仝。

## Tsiūnn-suànn

1. DNS 加一筆`ip.ithuan.tw` ê A 記錄，指到有 ZuGi ê主機。毋通加 AAAA，若無會顯示 IPv6，kah 其他服務看著ê無仝。
2. 等 DNS 生效，才開服務，SSL 憑證才簽會過。

      ```bash
      docker compose up -d
      ```

3. 開 <https://ip.ithuan.tw>，檢查：
   - IP 是家己ê對外 IP，毋是`172.`抑是`192.168.`開頭。
   - Tshi̍h「Kā IP khok--lo̍h-lâi」，貼出來kan-na有 IP。

欲換網域名，tī`.env`設定`VIRTUAL_HOST`。

改`nginx/default.conf`了後，愛重新載入設定：

```bash
docker compose exec nginx nginx -t
docker compose exec nginx nginx -s reload
```

## 試驗

先開 nginx：

```bash
docker run --rm -p 8080:80 \
  -v "$PWD/nginx:/etc/nginx/conf.d:ro" \
  -v "$PWD/html:/usr/share/nginx/html:ro" \
  nginx:1-alpine
```

閣走 behave：

```bash
pip install tox
tox -e behave
```

服務若毋是tī`http://localhost:8080`，用`HIANSI_IP_URL`設定網址。
