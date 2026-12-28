declare global {
  namespace NodeJS {
    interface ProcessEnv {
      AZ_STORAGE_ACCOUNT_BASEURL: string;
      AZ_STORAGE_CONNECTION_STRING: string;
      AZ_STORAGE_CONTAINER_NAME: string;
      NODE_ENV: 'development' | 'production' | 'test';
    }
  }
}

export {};