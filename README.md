# Techtonic - A Next.js Blog Application

[![Next.js](https://img.shields.io/badge/Next.js-v14-blue.svg?style=flat-square)](https://nextjs.org/)
[![Payload CMS](https://img.shields.io/badge/Payload_CMS-v2-brightgreen.svg?style=flat-square)](https://payloadcms.com/)
[![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-v3-blueviolet.svg?style=flat-square)](https://tailwindcss.com/)
[![Shadcn UI](https://img.shields.io/badge/shadcn/ui-latest-gray.svg?style=flat-square)](https://ui.shadcn.com/)
[![MongoDB](https://img.shields.io/badge/MongoDB-latest-orange.svg?style=flat-square)](https://www.mongodb.com/)

**Techtonic** is an example blog application built with **Next.js**, **Payload CMS** for content management, **Tailwind CSS** for styling, **shadcn/ui** for accessible UI components, and **MongoDB** as the database. It draws inspiration from the intuitive content management system of the [Prismic Blog](https://prismic.io/blog/). This project was primarily developed as a hands-on learning experience with Next.js, aiming to create a practical and functional blogging platform.

## Inspiration and Goal

The Prismic Blog serves as a key inspiration for Techtonic's design and user experience. The goal of this project was to:

* Gain a deeper understanding of Next.js features and best practices.
* Learn and integrate **Payload CMS** for content management.
* Utilize **Tailwind CSS** for rapid and responsive styling.
* Implement accessible and reusable UI components with **shadcn/ui**.
* Understand database interactions with **MongoDB**.
* Create a functional blog application with essential features.
* Develop a tangible project to showcase Next.js development skills.

## Tech Stack

* **Next.js:** A React framework for building server-rendered and statically generated applications.
* **Payload CMS:** A headless CMS for managing content with a flexible and developer-friendly API.
* **Tailwind CSS:** A utility-first CSS framework for rapid UI development.
* **shadcn/ui:** A collection of accessible and reusable UI components built using Radix UI and Tailwind CSS.
* **MongoDB:** A NoSQL database for storing application data.

## Features

Techtonic currently showcases the following features using mock data:

* **Browse Blog Posts:** Easily navigate through a list of blog articles.
* **Read Individual Posts:** View detailed content for each blog entry.
* **Clean and Responsive Design:** Enjoy a consistent and user-friendly experience across different devices, powered by Tailwind CSS.
* **Modern UI Components:** Utilizes accessible and stylish components from shadcn/ui.

## Getting Started

To get Techtonic up and running on your local machine, follow these steps:

1.  **Clone the Repository:**
    ```bash
    git clone <your_repository_url>
    cd techtonic
    ```

2.  **Install Dependencies:**
    ```bash
    npm install
    # or
    yarn install
    # or
    pnpm install
    ```

3.  **Configure Environment Variables:**
    Use the provided example file to set up your environment variables.

    ```bash
    # from the project root
    cp .env.example .env
    ```

    Then edit `.env` and set values appropriate for your setup. The project expects the following variables (see `.env.example`):

    ```
    DATABASE_URI=mongodb://127.0.0.1/payload-template-blank-3-0
    PAYLOAD_SECRET=YOUR_SECRET_HERE
    NEXT_PUBLIC_SITE_URL=http://localhost:3000
    AZ_STORAGE_ACCOUNT_BASEURL="https://example.blob.core.windows.net/"
    AZ_STORAGE_CONNECTION_STRING="DefaultEndpointsProtocol=https;AccountName=example;AccountKey=fakekey;EndpointSuffix=core.windows.net"
    AZ_STORAGE_CONTAINER_NAME="example"
    ```

    Notes:
    - Replace `YOUR_SECRET_HERE` with a strong, unique secret.
    - The Azure storage variables are required for file uploads with the Payload Cloud Storage plugin (Azure provider).

4.  **Run the Development Server:**
    ```bash
    npm run dev
    # or
    yarn dev
    # or
    pnpm dev
    ```

    Open your browser and navigate to [`http://localhost:3000`](http://localhost:3000) to view the application.

## Contributing

As this project was primarily for personal learning, contributions are not actively being sought at this time. However, feel free to fork the repository and experiment!

## Environment Variables Reference

For convenience, here is a quick reference of what each variable is used for:

- `DATABASE_URI` — MongoDB connection string for Payload CMS.
- `PAYLOAD_SECRET` — Secret used by Payload for auth and CSRF; choose a long, random value.
- `NEXT_PUBLIC_SITE_URL` — Public site URL used on the client side.
- `AZ_STORAGE_ACCOUNT_BASEURL` — Base URL of your Azure Blob Storage account.
- `AZ_STORAGE_CONNECTION_STRING` — Connection string for the Azure Storage account.
- `AZ_STORAGE_CONTAINER_NAME` — Container name used for uploads.

## Uploading Environment Values to GitHub Secrets

To upload selected environment values as repository secrets, install the [GitHub CLI](https://cli.github.com/) and authenticate it:

```powershell
gh auth login
Copy-Item .env.github.example .env.github.local
```

Edit `.env.github.local` and add the values you want to upload in `NAME=VALUE` format. You can copy the needed values from your local `.env` file or paste values retrieved from Azure CLI. Do not include values that should be public; for example, `NEXT_PUBLIC_SITE_URL` is usually better configured as a GitHub Actions variable. The populated `.env.github.local` file is ignored by Git.

Then run the script from the project root, replacing the repository name:

```powershell
python scripts/sync_github_secrets.py --repo OWNER/REPO
```

The script uses `gh secret set --env-file` and does not print secret values. GitHub CLI authentication must have permission to manage secrets for the target repository. To use a different file, pass `--env-file PATH`.

To copy only `AZ_STORAGE_CONNECTION_STRING`, `AZ_STORAGE_ACCOUNT_BASEURL`, and `AZ_STORAGE_CONTAINER_NAME` from your local `.env` into `.env.github.local` and upload them, run:

```powershell
python scripts/sync_github_secrets.py --repo OWNER/REPO --source-env .env
```

Add `--overwrite-env-file` only if you intend to replace an existing `.env.github.local`.

Alternatively, retrieve the Azure Storage connection string and blob endpoint with Azure CLI, then upload them with the container name you use for the app:

```powershell
python scripts/sync_github_secrets.py --repo OWNER/REPO --azure-storage-account ACCOUNT --azure-resource-group RESOURCE_GROUP --azure-container-name CONTAINER --overwrite-env-file
```

The Azure CLI identity needs permission to retrieve the Storage account connection string. The script keeps the connection string out of terminal output.

## License

[MIT](LICENSE) (Replace `LICENSE` with the actual license file if you have one)

## Acknowledgements

* Inspired by the [Prismic Blog](https://prismic.io/blog/).
* Built using the powerful combination of [Next.js](https://nextjs.org/), [Payload CMS](https://payloadcms.com/), [Tailwind CSS](https://tailwindcss.com/), [shadcn/ui](https://ui.shadcn.com/), and [MongoDB](https://www.mongodb.com/).

---

Thank you for checking out Techtonic!