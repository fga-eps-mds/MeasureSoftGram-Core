# Changelog

## [1.6.0](https://github.com/fga-eps-mds/MeasureSoftGram-Core/compare/v1.5.4...v1.6.0) (2026-12-09)


### Features

* **ci:** esteira de release automatizada com Release Please e Gate PyPI ([bcbd585](https://github.com/fga-eps-mds/MeasureSoftGram-Core/commit/bcbd585d623a5735bfca8346d400b698063fef5b))
* **ci:** implement release-please workflow with pypi safety gate ([3e35233](https://github.com/fga-eps-mds/MeasureSoftGram-Core/commit/3e352335f10b934b448dd0026ea7f056bafbac72))
* **security:** subcaracteristicas, medidas e esquemas de seguranca no modelo matematico ([#28](https://github.com/fga-eps-mds/MeasureSoftGram-Core/issues/28)) ([d56a5d9](https://github.com/fga-eps-mds/MeasureSoftGram-Core/commit/d56a5d9774c32e1702912619a7960c8fc8753f85))
* **transformations:** função de correlação f_sigma e prepara 1.5.5rc4 ([#23](https://github.com/fga-eps-mds/MeasureSoftGram-Core/issues/23)) ([2f56e77](https://github.com/fga-eps-mds/MeasureSoftGram-Core/commit/2f56e779f01c486503ebd817c89ca0353a8ab3d5))
* **weights:** centraliza no Core a validação dos pesos ([21b6a48](https://github.com/fga-eps-mds/MeasureSoftGram-Core/commit/21b6a483f0e1ee6814fd42c01e6eb0be0a6f37fe))
* **weights:** centraliza no Core a validação dos pesos (soma 100 por grupo) ([abe97dc](https://github.com/fga-eps-mds/MeasureSoftGram-Core/commit/abe97dc82b9ff4f6e71b0e37ba87b1a9b05575d5))


### Bug Fixes

* **analysis:** mantém como lista as métricas por arquivo com um único valor ([#30](https://github.com/fga-eps-mds/MeasureSoftGram-Core/issues/30)) ([b14252a](https://github.com/fga-eps-mds/MeasureSoftGram-Core/commit/b14252a13105942012abaec21ed9986ca456125d))
* **ci:** corrigir nome da organization no SonarCloud para fga-eps-mds-1 ([335972e](https://github.com/fga-eps-mds/MeasureSoftGram-Core/commit/335972eb2e14d82382c0374fa265cac0947d7533))
* **ci:** fixa gh-action-pypi-publish no SHA da v1.12.4 ([0cccafa](https://github.com/fga-eps-mds/MeasureSoftGram-Core/commit/0cccafa064fb6fac2abdcade3f818a1cc17f3b86))
* **ci:** fixa gh-action-pypi-publish no SHA da v1.12.4 ([13d257d](https://github.com/fga-eps-mds/MeasureSoftGram-Core/commit/13d257d7490855f6678cc70fbfca4a84ccea1ebf))
* **ci:** fixa gh-action-pypi-publish no SHA da v1.12.4 ([40a02a1](https://github.com/fga-eps-mds/MeasureSoftGram-Core/commit/40a02a143ee73768d09ee09effa793e9f0e4d512))
* **ci:** remove dynamic sonar organization property from ci ([dc12b09](https://github.com/fga-eps-mds/MeasureSoftGram-Core/commit/dc12b0981e2b7ffd6f8fe18c728607d88001d7ce))
* **ci:** update pypa/gh-action-pypi-publish to verified v1.12.4 SHA ([5bc8936](https://github.com/fga-eps-mds/MeasureSoftGram-Core/commit/5bc8936d503b193968cae428a0f98a05467f18e6))
* **config:** remove performance_efficiency da pré-configuração e prepara 1.5.5rc3 ([e19ace0](https://github.com/fga-eps-mds/MeasureSoftGram-Core/commit/e19ace0f4054fa751850e108f45f075df4531573))
* **config:** remove performance_efficiency da pré-configuração padrão ([055c5a7](https://github.com/fga-eps-mds/MeasureSoftGram-Core/commit/055c5a7f7a1701f1f2b649eaf11a0686c0a4e355))
* **coverage:** ajusta relatórios de testes e coleta de métricas do Core ([#26](https://github.com/fga-eps-mds/MeasureSoftGram-Core/issues/26)) ([e9ec68d](https://github.com/fga-eps-mds/MeasureSoftGram-Core/commit/e9ec68d6b842504cc51eb4e3f0e34bd16a710681))
* **quality:** violações critical e cobertura ≥ 90% no Core (QA-06, QA-12) ([#27](https://github.com/fga-eps-mds/MeasureSoftGram-Core/issues/27)) ([20e470b](https://github.com/fga-eps-mds/MeasureSoftGram-Core/commit/20e470b91d9b10ac66ae5d90902032dbdebcbb65))
* **transformations:** lança InvalidGainInterpretationValue para ganho inválido ([129e7d3](https://github.com/fga-eps-mds/MeasureSoftGram-Core/commit/129e7d382e8504f23c1074120074342917361ba5))
* **transformations:** lança InvalidGainInterpretationValue para ganho… ([a8c924d](https://github.com/fga-eps-mds/MeasureSoftGram-Core/commit/a8c924de712362f2e43e6bb8d0b6b83f26f1d134))


### Reverts

* **security:** remove a característica Segurança do modelo matemático ([#31](https://github.com/fga-eps-mds/MeasureSoftGram-Core/issues/31)) ([a254eba](https://github.com/fga-eps-mds/MeasureSoftGram-Core/commit/a254ebac23560d1e8c706621c809cbb468a159bd))


### Documentation

* [TASK32.04] tira a referência ao fork 2026.1 do PUBLISHING ([#36](https://github.com/fga-eps-mds/MeasureSoftGram-Core/issues/36)) ([2be9d2a](https://github.com/fga-eps-mds/MeasureSoftGram-Core/commit/2be9d2ae88e28919769128fdb3bb88b68b241864))
* **readme:** [TASK32.05] documenta core.ahp e validacao unica de pesos ([#40](https://github.com/fga-eps-mds/MeasureSoftGram-Core/issues/40)) ([023c7eb](https://github.com/fga-eps-mds/MeasureSoftGram-Core/commit/023c7ebc7057effd442c2d6f8e515328b8f8f18b))
