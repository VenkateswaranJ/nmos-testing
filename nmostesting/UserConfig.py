# Copyright (C) 2020 Advanced Media Workflow Association
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from . import Config as CONFIG

CONFIG.HTTP_TIMEOUT = 5
CONFIG.ENABLE_HTTPS = True
CONFIG.CERT_TRUST_ROOT_CA = False
CONFIG.ENABLE_DNS_SD = False
CONFIG.QUERY_API_HOST = "192.168.0.178"
CONFIG.QUERY_API_PORT = 9000
CONFIG.QUERY_API_PROTOCOL = "http"