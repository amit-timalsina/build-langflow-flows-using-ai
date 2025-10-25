export const config = {
  apiBaseUrl: "http://localhost:8000/chatkit",
  chatkitApiDomainKey: import.meta.env.VITE_CHATKIT_API_DOMAIN_KEY || "domain_pk_local_dev",
} as const;