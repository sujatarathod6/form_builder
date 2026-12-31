<p align="center"><img src=".github/banner.svg" width="100%" alt="Form Builder: a split screen with a form filling in beside help text"></p>

# Form Builder

**Fill in a form on the left, get help for that exact section on the right.** A design for a form platform made of small services, with the skeleton in place.

> [!IMPORTANT]
> **You're welcome to read this code. To run, copy, change or share it, [ask me first](https://github.com/Shreyas3435/form_builder/issues/new?title=Permission%20request&body=Who%20I%20am%3A%0A%0AWhat%20I%20want%20to%20use%3A%0A%0AWhat%20for%3A%0A).** It is not open source.
>
> **Want to help?** You can fork, run and change it to send a pull request. Start with [CONTRIBUTING.md](CONTRIBUTING.md).

> [!NOTE]
> **This is a scaffold, not a finished app.** Each service starts and answers a health check, and the page shows a welcome screen. Sign-in, saving and the editor are designed but not built.

## The design

```mermaid
flowchart TD
    F["Page<br/>React, port 5173"] --> G["Gateway<br/>8000"]
    G --> A["Forms<br/>8001"] --> DA[("Postgres")]
    G --> B["Artifacts<br/>8002"] --> DB[("Postgres")]
    G --> C["Help content<br/>8003"] --> DC[("Postgres")]
    G -.->|optional| D["Validation<br/>8004"]
    G -.->|optional| E["Notifications<br/>8005"]
```

<details>
<summary><b>Why does each service get its own database?</b></summary>

So one can be changed, restarted or replaced without breaking the others. They only talk through the gateway, never by reading each other's tables.
</details>

<details>
<summary><b>What happens if validation is down?</b></summary>

In the design, nothing stops. Validation and notifications are optional, so people can keep writing and saving.
</details>

## Built and planned

- [x] Six FastAPI services with Dockerfiles and health checks
- [x] Docker Compose file with three Postgres databases
- [x] React, TypeScript and Tailwind page shell
- [ ] Templates, sections and fields
- [ ] Sign-in with admin and user roles
- [ ] Split-screen editor that saves as you type
- [ ] Section-by-section validation

[CODE_TEMPLATES.md](CODE_TEMPLATES.md) and [IMPLEMENTATION_STATUS.md](IMPLEMENTATION_STATUS.md) have the plan in detail.

## Run it, once you have permission

You need Docker, with ports 5173, 8000 to 8005 and 5432 to 5434 free.

```sh
docker compose up -d
curl http://localhost:8000/health
```

The page is at <http://localhost:5173>, and each service lists its routes at `/docs`, for example <http://localhost:8001/docs>.

## Want to use it?

Ask, and tell me what you have in mind.

- [Open a permission request](https://github.com/Shreyas3435/form_builder/issues/new?title=Permission%20request&body=Who%20I%20am%3A%0A%0AWhat%20I%20want%20to%20use%3A%0A%0AWhat%20for%3A%0A) (public, with the questions filled in)
- Email [shreyass3435@gmail.com](mailto:shreyass3435@gmail.com) if you'd rather keep it private

Please wait for a yes before you use anything. The full terms are in [LICENSE](LICENSE).
