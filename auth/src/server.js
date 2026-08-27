import 'dotenv/config';
import cors from 'cors';
import express from 'express';
import helmet from 'helmet';
import morgan from 'morgan';
import {auth, requiredScopes} from 'express-oauth2-jwt-bearer';

const app = express();
const port = Number(process.env.PORT || 4000);
const domain = process.env.AUTH0_DOMAIN || '';
const audience = process.env.AUTH0_AUDIENCE || '';
const development = process.env.NODE_ENV !== 'production' && !domain;

app.use(helmet());
app.use(cors({origin: (process.env.ALLOWED_ORIGINS || 'http://localhost:3000,http://localhost:8080').split(',')}));
app.use(express.json({limit: '50kb'}));
app.use(morgan('combined'));

const validateAccessToken = development
  ? (_req, _res, next) => next()
  : auth({audience, issuerBaseURL: `https://${domain}/`, tokenSigningAlg: 'RS256'});

app.get('/health', (_req, res) => res.json({status: 'ok', service: 'skolofeed-auth'}));
app.get('/auth/config', (_req, res) => res.json({
  domain,
  audience,
  clientId: process.env.AUTH0_CLIENT_ID || '',
  redirectUri: process.env.AUTH0_REDIRECT_URI || 'http://localhost:3000/callback',
}));
app.get('/auth/me', validateAccessToken, (req, res) => {
  const claims = req.auth?.payload || {sub: 'development-admin', permissions: ['admin:all']};
  res.json({id: claims.sub, email: claims.email, name: claims.name, roles: claims['https://skolofeed.co.za/roles'] || [], permissions: claims.permissions || []});
});
app.get('/auth/admin-check', validateAccessToken, development ? (_req,_res,next)=>next() : requiredScopes('admin:all'), (_req, res) => res.json({authorised: true}));
app.use((err, _req, res, _next) => res.status(err.status || 500).json({error: err.code || 'server_error', message: err.message}));
app.listen(port, () => console.log(`SkoloFeed auth listening on ${port}`));
