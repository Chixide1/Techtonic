declare global {
  namespace NodeJS {
    interface ProcessEnv {
      AZ_STORAGE_CONNECTION_STRING: string;
      NODE_ENV: 'development' | 'production' | 'test';
    }
  }
}

export {};