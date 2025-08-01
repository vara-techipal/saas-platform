import { Module } from '@nestjs/common';
import { AuthService } from './auth.service';
import { UsersModule } from '../users/users.module'; // ✅ Import UsersModule
import { PassportModule } from '@nestjs/passport';
import { JwtModule } from '@nestjs/jwt';
import { JwtStrategy } from './jwt.strategy';
import { AuthController } from './auth.controller'; // ✅ Add controller if missing

@Module({
  imports: [
    UsersModule, // ✅ FIXED: This is required
    PassportModule,
    JwtModule.register({
      secret: 'top-secret-key', // In production: use .env or Azure Key Vault
      signOptions: { expiresIn: '1h' },
    }),
  ],
  controllers: [AuthController],
  providers: [AuthService, JwtStrategy],
})
export class AuthModule {}
