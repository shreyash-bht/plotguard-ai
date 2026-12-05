# Build the Spring Boot fat jar, then run it on a slim JRE.
FROM eclipse-temurin:21-jdk AS build
WORKDIR /workspace

# Cache dependency resolution separately from source changes.
COPY gradle ./gradle
COPY gradlew settings.gradle build.gradle ./
RUN sh ./gradlew dependencies --no-daemon --quiet

COPY src ./src
RUN sh ./gradlew bootJar --no-daemon -x test

FROM eclipse-temurin:21-jre
WORKDIR /app

ENV TZ=UTC \
    JAVA_TOOL_OPTIONS="-Duser.timezone=UTC"

# The boot jar and a plain jar can both be produced; pick the executable one.
COPY --from=build /workspace/build/libs /app/libs

EXPOSE 8080
ENTRYPOINT ["sh", "-c", "exec java -jar $(ls /app/libs/*.jar | grep -v plain | head -n1)"]
