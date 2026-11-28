# WorkManager (pulled in by google_mobile_ads) builds its Room database by
# reflection. R8 strips the generated *_Impl classes in release builds, which
# crashes the app at startup ("Failed to create an instance of
# androidx.work.impl.WorkDatabase").
-keep class * extends androidx.room.RoomDatabase { <init>(); }
-keep class androidx.work.impl.WorkDatabase_Impl { *; }
-keep class androidx.work.** { *; }
