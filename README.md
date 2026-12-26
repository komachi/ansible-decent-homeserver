# ansible-decent-homeserver

This is a playbook I use to provision my homeserver. This is meant to be sister project of [ansible-decent-desktop](https://github.com/komachi/ansible-decent-desktop) which offloads some tasks from my desktop, but can be used without it.

It runs on Debian GNU/Linux as base.

It uses very opinionated defaults with aim to be secure, usable, and provide preferably-local services for users of your homeserver.

## Install deps

```sh
poetry install
poetry run ansible-galaxy install -r requirements.yml
```

## Run

Firstly you need to run [ansible-decent-base](https://github.com/komachi/ansible-decent-base) playbook. This playbook depends on this.

```sh
poetry run ansible-playbook  -i hosts --ask-become-pass main.yml
```

## Hosts

| Host                     |   Local port | Service                                                                   |
|--------------------------|--------------|---------------------------------------------------------------------------|
| jellyfin.home.arpa       |         8096 | [Jellyfin](https://jellyfin.org)                                          |
| qbittorrent.home.arpa    |         8881 | [qBittorrent](https://qbittorrent.org)                                    |
| ipfs-dashboard.home.arpa |         5002 | [IPFS Dashboard](https://ipfs.tech)                                       |
| litellm.home.arpa        |         4000 | [LiteLLM](https://litellm.ai)                                             |
| qdrant.home.arpa         |         6333 | [Qdrant](https://qdrant.tech)                                             |
| i2pd.home.arpa           |         7070 | [i2pd](https://i2pd.website)                                              |
| rss-bridge.home.arpa     |           80 | [RSS-Bridge](https://rss-bridge.org)                                      |
| cook.home.arpa           |         9080 | [CookCLI](https://cooklang.org)                                           |
| homebox.home.arpa        |         7745 | [HomeBox](https://homebox.software)                                       |
| dvinyl.home.arpa         |         3099 | [DVinyl](https://kyonew.me/dvinyl)                                        |
| syncthing.home.arpa      |         8384 | [Syncthing](https://syncthing.net)                                        |
| bazarr.home.arpa         |         6767 | [Bazarr](https://bazarr.media)                                            |
| prowlarr.home.arpa       |         9696 | [Prowlarr](https://prowlarr.com)                                          |
| radarr.home.arpa         |         7878 | [Radarr](https://radarr.video)                                            |
| sonarr.home.arpa         |         8989 | [Sonarr](https://sonarr.tv)                                               |
| lidarr.home.arpa         |         8686 | [Lidarr](https://lidarr.audio)                                            |
| maintainerr.home.arpa    |         6246 | [Maintainerr](https://maintainerr.info)                                   |
| shelfmark.home.arpa      |         8084 | [Shelfmark](https://github.com/calibrain/shelfmark)                       |
| seerr.home.arpa          |         5055 | [Seerr](https://seerr.dev)                                                |
| slskd.home.arpa          |         5030 | [slskd](https://github.com/slskd/slskd)                                   |
| auth.home.arpa           |         9000 | [Authentik](https://goauthentik.io)                                       |
| llamacpp.home.arpa       |         8091 | [llamacpp](https://llama.app)                                             |
| home.arpa                |         8080 | [Glance](https://github.com/glanceapp/glance)                             |
| monero.home.arpa         |        18082 | [Monero](https://getmonero.org)                                           |
| miniflux.home.arpa       |         8081 | [Miniflux](https://miniflux.app)                                          |
| openwebui.home.arpa      |         5000 | [Open WebUI](https://openwebui.com)                                       |
| calibre.home.arpa        |         8083 | [Calibre-Web NextGen](https://github.com/new-usemame/Calibre-Web-NextGen) |
| romm.home.arpa           |         8089 | [RomM](https://romm.app)                                                  |
| romarr.home.arpa         |         6868 | [ROMArr](https://romarr.app)                                              |
| quotarr.home.arpa        |         8882 | [Quotarr](https://nesterov.cc/quotarr)                                    |

## Firewall rules

Basic firewall rules is defined in [ansible-decent-base](https://github.com/komachi/ansible-decent-base/blob/master/roles/firewall/templates/nftables.conf.j2).

WireGuard and SSH ports available only from your local network.

IPFS, i2pd, slskd can accept connections from outer internet, but dashboards and API are only available in WireGuard.

Services hosted on this server are routable only through [WireGuard](https://www.wireguard.com).

## Users

Users are managed by [Authentik](https://goauthentik.io), which provides SSO and same logins for every service. Some services are meant to be used by API keys, so they are exceptions.

## Databases

[PostgreSQL](https://www.postgresql.org), [Valkey](https://valkey.io) and [Qdrant](https://qdrant.tech) is available.
