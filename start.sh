#!/usr/bin/env bash
set -e
base="$HOME/lift-simulator"
case "${1:-}" in
  world)
    cd "$base/ardupilot_gazebo"
    export GZ_SIM_SYSTEM_PLUGIN_PATH="$PWD/build${GZ_SIM_SYSTEM_PLUGIN_PATH:+:$GZ_SIM_SYSTEM_PLUGIN_PATH}"
    export GZ_SIM_RESOURCE_PATH="$PWD/models:$PWD/worlds${GZ_SIM_RESOURCE_PATH:+:$GZ_SIM_RESOURCE_PATH}"
    exec gz sim -r "$PWD/worlds/iris_runway.sdf" --render-engine ogre ;;
  sitl)
    source "$HOME/venv-ardupilot/bin/activate"
    cd "$base/ardupilot"
    exec Tools/autotest/sim_vehicle.py -v ArduCopter -f gazebo-iris --model JSON --out=127.0.0.1:14552 ;;
  *) echo "Use bash start.sh world or bash start.sh sitl"; exit 1 ;;
esac
