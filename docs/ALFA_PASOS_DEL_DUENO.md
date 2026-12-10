# LA HORDA · Pasos del dueño para el alfa (Comic Con)

Esta guía es para vos, sin saber nada de servidores. Cada paso dice **dónde tocar** y **qué tiene que
aparecer**. Si algo no coincide, pará y mirá la sección **F (si algo falla)**.

**Qué necesitás:** una compu (es más cómodo que el celular), tu correo, el usuario de Fly.io (o a
quien instaló el servidor) y unos 20 minutos. Nada de esto toca el juego publicado ni el progreso de nadie.

> **Regla de oro:** las direcciones de base de datos, contraseñas y códigos secretos **no se pegan en
> ningún chat** (ni con Claude, ni WhatsApp, ni capturas). Se pegan **solo** en Neon / Fly.io.

---

## 0. Qué es cada cosa (leelo una vez)

El juego tiene **dos partes**:

1. **La página del juego** (lo que abre la gente en el celular).
2. **El servidor** (una compu en Internet que arma las salas multijugador, guarda las cuentas, el
   ranking, los intercambios y el panel de administración).

Hay **un solo servidor**, el de Fondal:

| Nombre | Dirección del juego | Dirección del servidor | Para qué |
|---|---|---|---|
| **Fondal** | https://fondalstudios.com/la-horda/jugar/ | `wss://fondalstudios.com/la-horda/red` | **El que usa el juego publicado.** Es el de la Comic Con. Está alojado en **Fly.io**. |

El servidor anterior ya se retiró: las cuentas que se habían creado ahí no existen en Fondal.

**Lo que el jugador nunca pierde:** su progreso queda guardado **en su propio celular**. Si el servidor
falla, "Jugar como invitado" y el modo SOLO andan igual, sin Internet.

---

## Lista corta (si tenés 5 minutos)

1. Abrí **https://fondalstudios.com/la-horda/red/api/health** y fijate que diga `"ok":true` y
   `"persistent":true` (paso **C**).
2. Si dice `"persistent":false` → hacé los pasos **A** y **B**.
3. Cargá las 4 variables "del evento" (paso **B.3**) para que el wifi de la Comic Con no frene a nadie.
4. El día del evento, 10 minutos antes: abrí la página de health otra vez y armá una sala de prueba
   con dos celulares (paso **E** y **F**).

---

## A. Crear la base de datos gratis en Neon (solo si hace falta)

Hace falta **solo si** el paso **C** dice `"persistent": false`. Sin base de datos (o sin disco
persistente), cada vez que el servidor se reinicia **se borran las cuentas, el ranking y los
intercambios pendientes**. (El juego le explica al jugador lo que pasó y su progreso sigue en su
celular, pero tiene que crear la cuenta de nuevo.)

1. Entrá a **https://neon.tech** → botón **Sign up** → elegí **Continue with Google** (o GitHub).
2. Si te pregunta, poné tu nombre y aceptá. Llegás al panel ("Console").
3. Tocá **Create project** (o **New project**):
   - **Project name**: `la-horda`
   - **Region**: elegí la más cercana a la región de la app en Fly.io (la ves en el panel de la app,
     en **Machines**: por ejemplo `gru` es San Pablo, `iad` Virginia, `fra` Frankfurt); en Neon elegí la
     del mismo lugar (ej. *AWS South America East 1 (São Paulo)*). Si no sabés, dejá la que viene.
   - Lo demás, como viene → **Create project**.
4. En la página del proyecto tocá el botón **Connect** (arriba a la derecha).
5. Aparece un cuadro con una dirección larga que empieza con `postgresql://` y termina con
   `?sslmode=require`. Tocá **Show password** (así la contraseña queda adentro de la dirección) y
   después **Copy snippet** / el ícono de copiar.
6. **No la pegues en ningún chat.** Si la querés guardar, en un gestor de contraseñas o un papel.
   La vas a pegar en el paso B como `DATABASE_URL`.

> Neon gratis: alcanza de sobra para el alfa y no vence. Si un día no entra nadie, la base "se duerme"
> y la primera vez tarda 1–2 segundos más: no hay que hacer nada.

---

## B. Cargar las variables en el servidor

Una **variable** es un par **nombre = valor** que el servidor lee al arrancar. Se cargan una vez.

### B.1 En Fly.io (servidor de Fondal)

> El servidor está en **Fly.io**. Si el que lo instaló fue otra persona, pedile acceso a la
> cuenta de Fly.io o pasale la tabla B.3.

1. Entrá a **https://fly.io/dashboard** e iniciá sesión.
2. Tocá la app del juego (la que atiende `fondalstudios.com/la-horda/red`).
3. En el menú de la app buscá **Secrets**.
4. Para cada variable: **New secret** (o **Add secret**) → **Name** = el nombre exacto, **Value** = el
   valor → guardar.
5. Fly.io reinicia la app sola al guardar un secreto (tarda ~1 minuto). Después, paso **C**.

### B.2 Desde la consola (quien tenga `flyctl`)

Lo mismo, en una línea por variable (reemplazá `<tu-app>` por el nombre de la app en Fly.io):

```bash
fly secrets set DATABASE_URL='postgresql://…' -a <tu-app>
```

No la escribas en un archivo del repositorio ni la pegues en un chat.

### B.3 Todas las variables (cuáles cargar)

**Imprescindibles (si no están):**

| Nombre (Key) | Valor | Para qué |
|---|---|---|
| `DATABASE_URL` | la dirección de Neon del paso A (empieza con `postgresql://`) | Guarda cuentas, ranking, panel y eventos **para siempre**. **Secreto.** No hace falta si el servidor ya dice `"persistent":true` (ver C). |
| `ALLOWED_ORIGINS` | `https://fondalstudios.com,https://drmarianojimenez94-sudo.github.io,https://rawcdn.githack.com,https://raw.githack.com` | Desde qué páginas se puede usar el servidor. (Fondal y GitHub Pages ya se aceptan siempre, pero dejala así.) |

**Para la Comic Con (recomendadas):** en un evento **todos los celulares del wifi del lugar salen a
Internet con la misma dirección**, y el servidor tiene frenos "por dirección" contra abusos. Con los
valores normales, después de 10 cuentas nuevas en una hora **nadie más podría crear cuenta**.

| Nombre (Key) | Valor para el evento | Normal | Qué frena |
|---|---|---|---|
| `REGISTER_MAX_IP` | `300` | 10 | cuentas nuevas por hora desde un mismo wifi |
| `AUTH_MAX_FAILS_IP` | `300` | 30 | contraseñas equivocadas cada 15 min desde un mismo wifi |
| `API_MAX_IP` | `3000` | 300 | pedidos por minuto desde un mismo wifi (guardado en la nube, ranking, chat…) |
| `ROOMS_MAX_IP` | `300` | 30 | consultas a "Salas abiertas" cada 10 segundos desde un mismo wifi |

Después del evento podés borrarlas (vuelven a los valores normales).

**Administración y Fundadores (solo si hace falta):**

| Nombre (Key) | Valor | Cuándo |
|---|---|---|
| `FOUNDER_SIGNUP_CODE` | un código inventado por vos, de **8 o más** letras y números | **Solo** si la cuenta `FacuGM` todavía no existe: permite crearla una vez (ver `docs/founders/OPERACION.md`). Después de crearla, **borrá esta variable**. |
| `ADMIN_USERS` | — | **No la crees.** El dueño (**NanoGM**) y los roles ya vienen en `server/operator-config.json`. Si la creás, **reemplaza** esa lista: si te olvidás de poner `NanoGM`, perdés el panel. |
| `FOUNDERS_JSON` | — | **No la crees** (reemplaza la lista de Fundadores de `server/operator-config.json`; es para pruebas). |

**Solo si usás un DISCO en lugar de base de datos** (un volumen de Fly.io):

| Nombre (Key) | Valor | Para qué |
|---|---|---|
| `DATA_DIR` | la carpeta del disco (ej. `/data`, donde está montado el volumen) | dónde se guardan los archivos |
| `DATA_PERSISTENT` | `1` | le dice al servidor que ese disco sobrevive a los reinicios (en Fly.io con `DATA_DIR` ya lo asume solo). Así `/api/health` dice `"persistent":true` y el juego no avisa "servidor de prueba". |

**Opcionales (no hace falta tocarlas):** `SESSION_DAYS` (días que dura la sesión, 60), `AUTH_MAX_FAILS`
(contraseñas mal por usuario, 8), `MAX_ROOMS` (salas a la vez, 300), `CHAT_BLOCKLIST` (palabras a tapar
en el chat, separadas por comas), `PGSSL` (no tocar), `TRUST_PROXY` (no tocar: en Fly.io es
automático).

**Nunca** cargues `SIM_LATENCY_MS`, `TRADE_DELIVER_TIMEOUT_MS` ni `HORDA_TEST_PG_URL`: son solo para
pruebas y harían el juego más lento. `PORT` lo pone Fly.io solo.

---

## C. Comprobar que funcionó

1. En el navegador (compu o celular) abrí **https://fondalstudios.com/la-horda/red/api/health**
2. Si el servidor estaba dormido o reiniciándose puede tardar **hasta 1 minuto** en contestar: esperá y recargá.
3. Vas a ver un texto corto entre llaves `{ … }`, sin diseño (es normal: es para máquinas). No hace
   falta entenderlo entero: **buscá estas palabras** (el orden puede cambiar):

| Si dice… | Significa | Qué hacer |
|---|---|---|
| `"ok":true,"store":"postgres","persistent":true,"status":"ready"` | Perfecto: base de datos conectada | Nada |
| `"ok":true,"store":"file","persistent":true` | Perfecto: guarda en un disco que sobrevive | Nada |
| `"store":"file","persistent":false` y un `"warning"` | **Sin base de datos**: las cuentas se borran al reiniciar | Pasos A y B (`DATABASE_URL`) |
| `"status":"error"` y un `"error":"…"` | La dirección de la base está mal copiada o la base no responde | Volvé a copiarla de Neon con **Show password** y pegala de nuevo en `DATABASE_URL`. Si dice `password authentication failed`, quedó mal la contraseña |
| `"status":"starting"` / `"ok":false` | Está arrancando | Recargá en 30 segundos |
| Página en blanco, "Not Found" o 404 | El servidor tiene una versión vieja (sin cuentas) | Paso D (actualizarlo) |
| No carga nunca | Servidor caído | Paso F |

4. También podés abrir **…/health** (sin `/api`): la segunda línea dice
   `cuentas: base de datos Postgres OK` (bien), `cuentas: ARCHIVO EN DISCO PERSISTENTE OK` (bien) o
   `cuentas: ARCHIVO EN DISCO (sin DATABASE_URL) · AVISO…` (falta la base).
5. Prueba real en el juego: en un celular **Crear cuenta**, jugá un minuto; en otro celular **Entrar**
   con el mismo usuario: tiene que aparecer el mismo oro y guardianes.

---

## D. Actualizar el servidor (redeploy manual)

Hace falta cuando hay cambios nuevos del juego en GitHub que el servidor todavía no tiene.

La actualización la hace quien instaló el servidor en Fly.io (desde su compu). No hay botón equivalente
seguro en el panel: pedíselo **antes** del evento, nunca durante. Después, paso **C**.

> Mientras se actualiza, las salas abiertas en ese momento se cierran. El juego avisa ("el servidor se
> reinició") y cada uno vuelve a un lugar donde puede seguir: **no actualices durante el evento**.

---

## E. Mantenerlo despierto durante la Comic Con

Según cómo esté configurada la app en Fly.io, el servidor puede **apagarse sin jugadores** y tardar
unos segundos en despertar (o reiniciarse alguna vez). El juego lo maneja (muestra "Despertando el
servidor… 23 s" y reintenta solo), pero en un stand es mejor que esté despierto.

**Opción 1 (lo mínimo):** 1 o 2 minutos antes de que empiece a jugar la gente, abrí la página de
health (paso C) y esperá a que conteste.

**Opción 2 (automático y gratis): UptimeRobot** visita el servidor cada 5 minutos y así no se duerme.
1. Entrá a **https://uptimerobot.com** → **Register for FREE** → creá la cuenta y confirmá el correo.
2. En el panel tocá **+ New monitor** (o **Add New Monitor**).
3. **Monitor type**: `HTTP(s)`.
4. **Friendly name**: `La Horda servidor`.
5. **URL**: la de health **sin `/api`**: `https://fondalstudios.com/la-horda/red/health`
6. **Monitoring interval**: `5 minutes` (el mínimo gratis).
7. Si te ofrece avisos por correo, dejá tu correo: te escribe si el servidor se cae.
8. **Create monitor**. En un minuto tiene que aparecer **Up** en verde.

Límites a tener en cuenta:
- Fly.io: depende de cómo lo configuró quien lo instaló (si apaga máquinas sin uso). El monitor de
  UptimeRobot no hace daño: dejalo igual.
- Aunque esté despierto, el servidor puede reiniciarse alguna vez: con base de datos no se pierde
  nada; las partidas en curso se cortan y el juego lo explica.

---

## F. El día del evento: qué hacer si algo falla

**Antes de abrir el stand (10 minutos):**
- [ ] Abrí la página de health (C): `"ok":true` y `"persistent":true`.
- [ ] En dos celulares: uno **Crear sala online** (Arena → Sala → pestaña Sala online), el otro
      **Multijugador → Unirse con código**. Comenzar, jugar 1 minuto.
- [ ] Probá **Crear cuenta** en un celular (con el wifi del lugar).
- [ ] Wifi del lugar flojo: tené un celular con datos para compartir Internet.

**Si pasa esto…**

| Lo que ves | Qué hacer |
|---|---|
| "Despertando el servidor… N s" | Normal la primera vez (hasta 1 minuto). Esperá: se conecta solo. |
| "El servidor no respondió" después de 1–2 minutos | Abrí la página de health. Si no carga: en Fly.io → la app → **Monitoring** / **Logs** (mirar el último error) y avisale a quien lo instaló; mientras tanto, que la gente juegue **SOLO** (no depende del servidor). |
| "El servidor se reinició" / "La sala ya no existe" | El servidor se reinició. El anfitrión toca **Crear sala online** de nuevo y pasa el **código nuevo**. |
| "Reconectando con la partida… (intento N de 8)" | Corte de red de ese celular: esperá unos segundos, vuelve solo. |
| "Esperando al anfitrión…" | El celular del anfitrión bloqueó la pantalla o perdió señal: que la desbloquee. |
| "No se pudo crear la cuenta" / "Muchos intentos" | Faltan las variables del evento (B.3: `REGISTER_MAX_IP`, `AUTH_MAX_FAILS_IP`, `API_MAX_IP`). Mientras tanto: **Jugar como invitado**. |
| "El servidor de prueba se reinició y borró las cuentas" | El servidor no tiene base de datos (C dice `"persistent":false`). Hacé A y B después del evento; hoy, la gente crea la cuenta de nuevo (su progreso sigue en su celular). |
| "Esta función todavía no está disponible en el servidor" | El servidor tiene una versión vieja: paso D (fuera del horario del evento). El resto del juego anda. |
| "SALA COMPLETA" | Una sala admite 4 jugadores: el 5º crea otra sala. |
| Nada anda online | Todos a **SOLO**: el juego entero funciona sin servidor. |

---

## Cobrar con Mercado Pago y salir al mercado

Cuando el alfa ande, los dos documentos siguientes son los pasos para cobrar y para el lanzamiento (el cobro viene **apagado** hasta que vos cargues tus credenciales):

- **Conectar Mercado Pago, paso a paso**: `docs/commercial/MERCADO_PAGO_PASO_A_PASO.md`
- **Cómo salir al mercado** (calendario, métricas, riesgos, qué no hacer): `docs/commercial/SALIDA_AL_MERCADO.md`
- Borradores legales (revisar con abogado antes de publicar): `docs/legal/`

---

## Referencia técnica (para quien ayude)

- Variables leídas por el servidor: `server/relay.js` (cabecera), `server/accounts.js` (cabecera),
  `server/operator-config.json` (dueño NanoGM, Fundadores, roles), `docs/founders/OPERACION.md`.
- Endpoints de control: `GET /health` (texto), `GET /api/health` (JSON: `ok`, `store`
  = `postgres`|`file`, `persistent`, `status` = `starting`|`ready`|`error`, `warning`, `error`),
  `GET /api/rooms` (salas públicas).
- Guías previas: `docs/ACCOUNTS_DEPLOY.md` (cuentas y Neon/Supabase/volumen de Fly.io),
  `docs/MULTIPLAYER_B1.md` (multijugador), `docs/commercial/DESPLIEGUE_FONDAL.md` (servidor propio).
- Pruebas del comportamiento "servidor que se duerme o se reinicia" (dormido, reinicio en sala y en partida, servidor
  viejo): `tools/net-test/server_restart.js`, `tools/net-test/old_server.js`, `tools/net-test/coldstart.js`.


## Si "Guerra de Cristales" muestra "No esta: /crystal-wars.html" (o dice que no está publicada)

Ese texto no sale del juego: lo devuelve el servidor donde está publicado, porque **tiene una versión vieja del juego**.
Guerra de Cristales ahora es una pantalla **dentro de `index.html`** (ya no es una página aparte), así que la solución es
**publicar la versión actual completa del juego**: `index.html`, `crystal-wars.html` (solo redirige los enlaces de invitación
viejos), `manifest.webmanifest` y las carpetas `css/`, `js/` y `assets/`. No hace falta publicar `tools/`, `docs/`, `server/` ni
`art-source/`. Si el servidor publica una lista fija de archivos, agregá la que imprime:

```
node tools/crystal-wars/required-files.js
```

Si el juego publicado es una versión vieja, el botón avisa "todavía no está publicada en este servidor" en lugar de mostrar una
pantalla negra. Además conviene redesplegar el servidor de salas (`server/relay.js`, en Fly.io) con la versión actual: si no, puede
responder "El servidor necesita actualizarse" al crear salas de Cristales.
