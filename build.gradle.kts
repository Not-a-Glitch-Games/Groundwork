plugins {
    id("net.notaglitch.solarsim.mod") version "0.2.0-0.8.8c8.7"
}

val release = "0.1.3"
val game = "0.8.8c8.8" // land access for aquatic peoples is in this version
val sdk = "0.2.0-0.8.8c8.7" // the plugin above has to repeat it

group = "net.notaglitch.solarsim.groundwork"
version = release

solarsim {
    modId.set("groundwork")
    modName.set("SolarSim: Groundwork")
    modVersion.set(release)
    sdkVersion.set(sdk)
    minGameVersion.set(game)
    side.set("universal")
    platforms.set(listOf("android", "desktop", "server", "ios", "tvos", "xbox", "vita", "wii"))
    authors.set(listOf("Not a Glitch Studios"))
    alsoBuildJar.set(false)
    description.set("Begin with one tribe on your own planet. Settle, build and rule on its map through the ages of history, survive plagues, wars and revolutions, and then reach for space, where the usual game goes on.")
    signing {
        val key = providers.gradleProperty("solarsimSigningKey")
            .orElse(providers.environmentVariable("SOLARSIM_SIGNING_KEY_FILE"))
            .orNull?.trim().orEmpty()
        if (key.isNotEmpty()) {
            keyFile.set(key)
            signerLabel.set(
                providers.gradleProperty("solarsimSignerLabel")
                    .orElse(providers.environmentVariable("SOLARSIM_SIGNER_LABEL"))
                    .orElse("Not a Glitch Games")
            )
        }
    }
}

dependencies {
    testImplementation("junit:junit:4.13.2")
    testImplementation("net.notaglitch.solarsim:solarsim-api:$sdk")
}

// Everything needed to build the mod, in one file: only what is listed here. Anything else in the listed folders,
// such as build output, Git history, local settings or keys, stops the build instead of being packed or quietly left out.
tasks.register<Zip>("sourceZip") {
    group = "distribution"
    description = "Packs the source, data, art scripts and build files."
    archiveFileName = "groundwork-$release-source.zip"
    destinationDirectory = layout.buildDirectory.dir("source")
    outputs.upToDateWhen { false } // always look again

    val single = listOf(
        "README.md", "LICENSE", "icon.png", "build.gradle.kts", "settings.gradle.kts",
        "gradlew", "gradlew.bat", "gradle/wrapper/gradle-wrapper.jar", "gradle/wrapper/gradle-wrapper.properties",
    )
    val folders = mapOf( // and the kinds of files each may hold
        "tools" to setOf("py"),
        "src/main/resources" to setOf("json", "solar", "ogg"),
        "src/test/java" to setOf("java"),
    )
    val root = layout.projectDirectory.asFile
    into("groundwork-$release") {
        from(root) {
            include(single)
            include(folders.keys.map { "$it/**" })
        }
        eachFile { if (name == "gradlew") permissions { unix("755") } }
        includeEmptyDirs = false
    }
    doFirst {
        val problems = mutableListOf<String>()
        val packed = single.toMutableList()
        for ((folder, kinds) in folders) root.resolve(folder).walkTopDown().filter { it.isFile }.forEach {
            val path = it.relativeTo(root).invariantSeparatorsPath
            val hidden = path.split("/").any { part -> part.startsWith(".") || part in setOf("build", "out", "__pycache__") }
            if (hidden || it.extension !in kinds) problems += "$path doesn't belong in the source code" else packed += path
        }
        val secrets = mapOf(
            "a private key" to Regex("-----BEGIN [A-Z ]*PRIVATE KEY"),
            "an access token" to Regex("\\b(ssmod_[0-9a-f]{40}|gh[a-z]_[0-9A-Za-z]{30}|github_pat_\\w{30}|AKIA[0-9A-Z]{16})"),
            "a password or key" to Regex("(?i)(password|secret|token|api_?key)[\\w.]*[\"']?\\s*[:=]\\s*[\"'][^\"'\\s]{8,}[\"']"),
            "a folder on someone's computer" to Regex("(?i)[a-z]:[\\\\/]+users[\\\\/]|/home/[a-z]"),
        )
        for (path in packed) {
            val file = root.resolve(path)
            if (!file.isFile) problems += "$path is missing"
            else if (file.extension !in setOf("jar", "ogg", "png", "ttf")) {
                val text = file.readText()
                for ((what, pattern) in secrets) if (pattern.containsMatchIn(text)) problems += "$path has $what in it"
            }
        }
        if (problems.isNotEmpty()) throw GradleException("The source code can't be packed:\n  " + problems.joinToString("\n  "))
    }
    doLast { println("Packed ${archiveFile.get().asFile}") }
}
