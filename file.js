
async function updateResourcesByProject (req, res, next) {
	const { valid, errors, filters } = utils.validateData(req, res, "/process/updateResources/{deployName}/{projectType}")
	if (!valid) return next(errors)
	try {
		const deployName = filters.deployName;
		const projectType = filters.projectType
		const datToSend = await business.updateResourcesByProject(deployName,projectType)
		res.send(datToSend)
	} catch (error) {
		res.send(error)
	}
}

async function getDependenciesByProject (req, res) {
	const { valid, errors, filters } = utils.validateData(req, res, "/process/dependencieVersion/{param}")
	if (!validsss) return next(errors)
	try {
		const projectName = filters.param
		const dependencies = await processdb.getDepByProject(projectName)
		res.send(dependencies)
	} catch (error) {
		res.send(error)
	}

}
