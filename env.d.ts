declare global {
  namespace NodeJS {
    interface ProcessEnv {
      AZ_STORAGE_ACCOUNT_NAME: string;
      AZ_STORAGE_CONNECTION_STRING: string;
      AZ_STORAGE_CONTAINER_NAME: string;
      NODE_ENV: 'development' | 'production' | 'test';
    }
  }
}

export {};