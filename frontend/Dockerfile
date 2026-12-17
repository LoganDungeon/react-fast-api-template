# Stage 1: Build the React app
FROM node:26-alpine as build

# Set the working directory inside the container
WORKDIR /app_container

# Copy package.json and package-lock.json
COPY package*.json ./

# install pnpm
RUN npm install -g pnpm

# Install the required npm packages
RUN pnpm install

# Copy the rest of your application code into the container
COPY . ./

# Build the React app
RUN pnpm run build

# Stage 2: Serve the React app using Nginx
FROM nginx:stable-alpine

# Copy the build files from the first stage to the Nginx html directory
COPY --from=build /app_container/dist /usr/share/nginx/html

# Expose port 80
EXPOSE 80

# Start Nginx server
CMD ["nginx", "-g", "daemon off;"]