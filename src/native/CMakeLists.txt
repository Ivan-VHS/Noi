cmake_minimum_required(VERSION 3.20)
project(NoiCineCore VERSION 1.5.2 LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

find_package(Threads REQUIRED)

add_library(noi_cinecore STATIC src/studio_core.cpp src/frame_metrics.cpp)
target_include_directories(noi_cinecore PUBLIC ${CMAKE_CURRENT_SOURCE_DIR}/include)
target_compile_features(noi_cinecore PUBLIC cxx_std_20)
target_link_libraries(noi_cinecore PUBLIC Threads::Threads)
set_target_properties(noi_cinecore PROPERTIES POSITION_INDEPENDENT_CODE ON)

if(MSVC)
    target_compile_options(noi_cinecore PRIVATE /W4 /permissive-)
else()
    target_compile_options(noi_cinecore PRIVATE -Wall -Wextra -Wpedantic)
endif()

add_executable(noi_native_smoke src/smoke.cpp)
target_link_libraries(noi_native_smoke PRIVATE noi_cinecore)

enable_testing()
add_test(NAME noi_native_core_smoke COMMAND noi_native_smoke)

# Reaper provider adapter: exports existing Noi media and frame-budget policy
# through a bounded C ABI; it does not duplicate the media kernel.
add_library(noi_reaper_provider SHARED src/reaper_provider.cpp)
target_include_directories(noi_reaper_provider PUBLIC
    ${CMAKE_CURRENT_SOURCE_DIR}/include
    ${CMAKE_CURRENT_SOURCE_DIR}/../../sdk/reaper/include
)
target_link_libraries(noi_reaper_provider PRIVATE noi_cinecore)
target_compile_definitions(noi_reaper_provider PRIVATE NOI_REAPER_PROVIDER_BUILD=1)
set_target_properties(noi_reaper_provider PROPERTIES POSITION_INDEPENDENT_CODE ON)
target_compile_features(noi_reaper_provider PUBLIC cxx_std_20)
if(MSVC)
    target_compile_options(noi_reaper_provider PRIVATE /W4 /permissive-)
else()
    target_compile_options(noi_reaper_provider PRIVATE -Wall -Wextra -Wpedantic -Wconversion -Wshadow)
endif()

add_executable(noi_reaper_provider_tests src/reaper_provider_tests.cpp)
target_link_libraries(noi_reaper_provider_tests PRIVATE noi_reaper_provider)
if(MSVC)
    target_compile_options(noi_reaper_provider_tests PRIVATE /W4 /permissive-)
else()
    target_compile_options(noi_reaper_provider_tests PRIVATE -Wall -Wextra -Wpedantic -Wconversion -Wshadow)
endif()
add_test(NAME noi_reaper_provider_abi_v1 COMMAND noi_reaper_provider_tests)

option(NOI_WITH_QT6_WIDGETS "Build the optional Qt6 Widgets host shell (not required by the core)" OFF)
if(NOI_WITH_QT6_WIDGETS)
    find_package(Qt6 6.5 REQUIRED COMPONENTS Widgets)
    message(STATUS "Qt6 Widgets found. The application front-end remains the Python/Tk host until a native FFplay surface adapter is enabled.")
endif()
