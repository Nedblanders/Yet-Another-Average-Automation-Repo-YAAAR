# SNMP MIB module (CISCO-SAA-APM-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SAA-APM-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:01:52 2026
# On host DESKTOP-8D68KPO platform Windows version 11 by user carso
# Using Python version 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)]

if 'mibBuilder' not in globals():
    import sys

    sys.stderr.write(__doc__)
    sys.exit(1)

# Import base ASN.1 objects even if this MIB does not use it

(Integer,
 OctetString,
 ObjectIdentifier) = mibBuilder.importSymbols(
    "ASN1",
    "Integer",
    "OctetString",
    "ObjectIdentifier")

(NamedValues,) = mibBuilder.importSymbols(
    "ASN1-ENUMERATION",
    "NamedValues")
(ConstraintsIntersection,
 ConstraintsUnion,
 SingleValueConstraint,
 ValueRangeConstraint,
 ValueSizeConstraint) = mibBuilder.importSymbols(
    "ASN1-REFINEMENT",
    "ConstraintsIntersection",
    "ConstraintsUnion",
    "SingleValueConstraint",
    "ValueRangeConstraint",
    "ValueSizeConstraint")

# Import SMI symbols from the MIBs this MIB depends on

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(OwnerString,) = mibBuilder.importSymbols(
    "IF-MIB",
    "OwnerString")

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

(ModuleCompliance,
 NotificationGroup,
 ObjectGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup",
    "ObjectGroup")

(Bits,
 Counter32,
 Counter64,
 Gauge32,
 Integer32,
 IpAddress,
 ModuleIdentity,
 MibIdentifier,
 NotificationType,
 ObjectIdentity,
 MibScalar,
 MibTable,
 MibTableRow,
 MibTableColumn,
 TimeTicks,
 Unsigned32,
 iso) = mibBuilder.importSymbols(
    "SNMPv2-SMI",
    "Bits",
    "Counter32",
    "Counter64",
    "Gauge32",
    "Integer32",
    "IpAddress",
    "ModuleIdentity",
    "MibIdentifier",
    "NotificationType",
    "ObjectIdentity",
    "MibScalar",
    "MibTable",
    "MibTableRow",
    "MibTableColumn",
    "TimeTicks",
    "Unsigned32",
    "iso")

(DisplayString,
 PhysAddress,
 RowStatus,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoSaaApmMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 177)
)
if mibBuilder.loadTexts:
    ciscoSaaApmMIB.setRevisions(
        ("2000-10-10 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoSaaApmMIB.setLastUpdated("200010100000Z")
if mibBuilder.loadTexts:
    ciscoSaaApmMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoSaaApmMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-saa@cisco.com")
if mibBuilder.loadTexts:
    ciscoSaaApmMIB.setDescription("Acronyms and Terms: SAA - Service Assurance Agent APM - Application Performance Monitoring A MIB for controlling SAA APM. APM provides a framework for running scripts, written in TCL language, which help emulate the data flows of an application. Through this emulation, the performance of an application across a network can be computed. The parameters required to perform an operation are defined in a 'config file' as defined by saaApmCtrlScriptCfgURL. This MIB has three OBJECT group. 'saaApmAppl' group contains global objects while 'saaApmCtrl' group contains the objects to control the APM operation. Controlling includes creation and deletion of the operation and initiating a result-transfer for the operation. 'saaApmOper' group contains objects to get the statistics of the operation.")


# Types definitions


# TEXTUAL-CONVENTIONS



class SaaApmOperErrorCode(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10,
              11)
        )
    )
    namedValues = NamedValues(
        *(("noError", 1),
          ("ftpDnldErr", 2),
          ("targetDown", 3),
          ("scriptErr", 4),
          ("socketErr", 5),
          ("internalErr", 6),
          ("digestErr", 7),
          ("fileHeaderErr", 8),
          ("fileFormatErr", 9),
          ("cacheFull", 10),
          ("lowMem", 11))
    )

    if mibBuilder.loadTexts:
        description = "Represents the various errors that could occur during APM operation. noError(1) - There are no errors. ftpDnldErr(2) - ftp download error while downloading the script/data/config file. targetDown(3) - Target device is down. scriptErr(4) - The Script has syntax or other errors. socketErr(5) - Socket error occurred while executing the application script. internalErr(6) - Errors other than described here. digestErr(7) - This error indicates that the authentication digest is invalid. fileHeaderErr(8) - The header length for the script/scheduler file doesn't match the requirements. fileFormatErr(9) - It indicates an invalid file format. cacheFull(10) - Cache for storing the script/scheduler/data file is full. lowMem(11) - Free memory is less than saaApmApplFreeMemLowWaterMark."


class SaaApmDataTransErrorCode(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("noError", 1),
          ("ftpErr", 2),
          ("timeoutErr", 3))
    )

    if mibBuilder.loadTexts:
        description = "Represents the various error code for APM data transfer. noError(1) - No Error. ftpErr(2) - FTP error while uploading results. timeoutErr(3) - Time out error while uploading results."


# MIB Managed Objects in the order of their OIDs

_CiscoSaaApmMIBObjects_ObjectIdentity = ObjectIdentity
ciscoSaaApmMIBObjects = _CiscoSaaApmMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 177, 1)
)
_SaaApmAppl_ObjectIdentity = ObjectIdentity
saaApmAppl = _SaaApmAppl_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 177, 1, 1)
)


class _SaaApmApplMajorVersion_Type(Integer32):
    """Custom type saaApmApplMajorVersion based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 50),
    )


_SaaApmApplMajorVersion_Type.__name__ = "Integer32"
_SaaApmApplMajorVersion_Object = MibScalar
saaApmApplMajorVersion = _SaaApmApplMajorVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 177, 1, 1, 1),
    _SaaApmApplMajorVersion_Type()
)
saaApmApplMajorVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    saaApmApplMajorVersion.setStatus("current")
if mibBuilder.loadTexts:
    saaApmApplMajorVersion.setDescription("SAA APM application major version.")


class _SaaApmApplMinorVersion_Type(Integer32):
    """Custom type saaApmApplMinorVersion based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 50),
    )


_SaaApmApplMinorVersion_Type.__name__ = "Integer32"
_SaaApmApplMinorVersion_Object = MibScalar
saaApmApplMinorVersion = _SaaApmApplMinorVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 177, 1, 1, 2),
    _SaaApmApplMinorVersion_Type()
)
saaApmApplMinorVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    saaApmApplMinorVersion.setStatus("current")
if mibBuilder.loadTexts:
    saaApmApplMinorVersion.setDescription("SAA APM application minor version.")


class _SaaApmApplMaxOper_Type(Integer32):
    """Custom type saaApmApplMaxOper based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 50),
    )


_SaaApmApplMaxOper_Type.__name__ = "Integer32"
_SaaApmApplMaxOper_Object = MibScalar
saaApmApplMaxOper = _SaaApmApplMaxOper_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 177, 1, 1, 3),
    _SaaApmApplMaxOper_Type()
)
saaApmApplMaxOper.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    saaApmApplMaxOper.setStatus("current")
if mibBuilder.loadTexts:
    saaApmApplMaxOper.setDescription("This object defines the maximum total number of operations that can be configured.")


class _SaaApmApplFreeMemLowWaterMark_Type(Integer32):
    """Custom type saaApmApplFreeMemLowWaterMark based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_SaaApmApplFreeMemLowWaterMark_Type.__name__ = "Integer32"
_SaaApmApplFreeMemLowWaterMark_Object = MibScalar
saaApmApplFreeMemLowWaterMark = _SaaApmApplFreeMemLowWaterMark_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 177, 1, 1, 4),
    _SaaApmApplFreeMemLowWaterMark_Type()
)
saaApmApplFreeMemLowWaterMark.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    saaApmApplFreeMemLowWaterMark.setStatus("current")
if mibBuilder.loadTexts:
    saaApmApplFreeMemLowWaterMark.setUnits("bytes")
if mibBuilder.loadTexts:
    saaApmApplFreeMemLowWaterMark.setDescription("If APM determines that the available free processor memory has fallen below this mark, new operations will not be configurable until the amount of available free memory is greater than this mark. Available free memory is indicated by the object, ciscoMemoryPoolFree. This object's value should not be set so high as to approach or exceed the free processor memory available on the managed device.")


class _SaaApmApplOperCapacity_Type(Gauge32):
    """Custom type saaApmApplOperCapacity based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 50),
    )


_SaaApmApplOperCapacity_Type.__name__ = "Gauge32"
_SaaApmApplOperCapacity_Object = MibScalar
saaApmApplOperCapacity = _SaaApmApplOperCapacity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 177, 1, 1, 5),
    _SaaApmApplOperCapacity_Type()
)
saaApmApplOperCapacity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    saaApmApplOperCapacity.setStatus("current")
if mibBuilder.loadTexts:
    saaApmApplOperCapacity.setDescription("This object defines the number of new operations that can be configured on the device. The number is obtain by dividing the memory available for APM by the average memory used for each APM operation. The available memory for APM is computed by taking the difference between Free Memory on the device and saaApmApplFreeMemLowWaterMark. If the current number of operation configured is equal to saaApmApplMaxOper then saaApmApplOperCapacity is zero.")
_SaaApmCtrl_ObjectIdentity = ObjectIdentity
saaApmCtrl = _SaaApmCtrl_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 177, 1, 2)
)
_SaaApmCtrlTable_Object = MibTable
saaApmCtrlTable = _SaaApmCtrlTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 177, 1, 2, 1)
)
if mibBuilder.loadTexts:
    saaApmCtrlTable.setStatus("current")
if mibBuilder.loadTexts:
    saaApmCtrlTable.setDescription("A set of parameters to create, control and destroy an APM Operation.")
_SaaApmCtrlEntry_Object = MibTableRow
saaApmCtrlEntry = _SaaApmCtrlEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 177, 1, 2, 1, 1)
)
saaApmCtrlEntry.setIndexNames(
    (0, "CISCO-SAA-APM-MIB", "saaApmCtrlIndex"),
)
if mibBuilder.loadTexts:
    saaApmCtrlEntry.setStatus("current")
if mibBuilder.loadTexts:
    saaApmCtrlEntry.setDescription("Parameters for controlling APM operation.")


class _SaaApmCtrlIndex_Type(Integer32):
    """Custom type saaApmCtrlIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_SaaApmCtrlIndex_Type.__name__ = "Integer32"
_SaaApmCtrlIndex_Object = MibTableColumn
saaApmCtrlIndex = _SaaApmCtrlIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 177, 1, 2, 1, 1, 1),
    _SaaApmCtrlIndex_Type()
)
saaApmCtrlIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    saaApmCtrlIndex.setStatus("current")
if mibBuilder.loadTexts:
    saaApmCtrlIndex.setDescription("This object uniquely identifies a row int the saaApmCtrlTable. This is a pseudo-random number selected by the management station when creating a row via the saaApmCtrlStatus object. If the pseudo-random number is already in use, an 'inconsistentValue' error will be returned by the agent.")
_SaaApmCtrlScriptCfgURL_Type = SnmpAdminString
_SaaApmCtrlScriptCfgURL_Object = MibTableColumn
saaApmCtrlScriptCfgURL = _SaaApmCtrlScriptCfgURL_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 177, 1, 2, 1, 1, 2),
    _SaaApmCtrlScriptCfgURL_Type()
)
saaApmCtrlScriptCfgURL.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    saaApmCtrlScriptCfgURL.setStatus("current")
if mibBuilder.loadTexts:
    saaApmCtrlScriptCfgURL.setDescription("This URL defines the location of the config file required to measure the performance of the application. It also defines which protocol should be used in downloading the file. For example ftp://joe:mybirthday@myhost/smtp/smtp.cfg The config file contains the parameters required to start and run the operation. Operation/Results control variables, the URL's of the scheduler, and script/data scriptfiles are all possible parameters contained in the config file.")


class _SaaApmCtrlOwner_Type(OwnerString):
    """Custom type saaApmCtrlOwner based on OwnerString"""
    subtypeSpec = OwnerString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 48),
    )


_SaaApmCtrlOwner_Type.__name__ = "OwnerString"
_SaaApmCtrlOwner_Object = MibTableColumn
saaApmCtrlOwner = _SaaApmCtrlOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 177, 1, 2, 1, 1, 3),
    _SaaApmCtrlOwner_Type()
)
saaApmCtrlOwner.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    saaApmCtrlOwner.setStatus("current")
if mibBuilder.loadTexts:
    saaApmCtrlOwner.setDescription("Identifies the entity that created this table row.")


class _SaaApmCtrlInitDataTrans_Type(TruthValue):
    """Custom type saaApmCtrlInitDataTrans based on TruthValue"""
    defaultValue = 2


_SaaApmCtrlInitDataTrans_Type.__name__ = "TruthValue"
_SaaApmCtrlInitDataTrans_Object = MibTableColumn
saaApmCtrlInitDataTrans = _SaaApmCtrlInitDataTrans_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 177, 1, 2, 1, 1, 4),
    _SaaApmCtrlInitDataTrans_Type()
)
saaApmCtrlInitDataTrans.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    saaApmCtrlInitDataTrans.setStatus("current")
if mibBuilder.loadTexts:
    saaApmCtrlInitDataTrans.setDescription("This object is set to TRUE to initiate result transfer. Results are transferred to a server specified in the control file. It is set back automatically to 'false' by this system once the results are transferred.")
_SaaApmCtrlDataTransTime_Type = TimeStamp
_SaaApmCtrlDataTransTime_Object = MibTableColumn
saaApmCtrlDataTransTime = _SaaApmCtrlDataTransTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 177, 1, 2, 1, 1, 5),
    _SaaApmCtrlDataTransTime_Type()
)
saaApmCtrlDataTransTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    saaApmCtrlDataTransTime.setStatus("current")
if mibBuilder.loadTexts:
    saaApmCtrlDataTransTime.setDescription("This object indicates the time of the last result transfer attempt.")
_SaaApmCtrlDataTransStatus_Type = SaaApmDataTransErrorCode
_SaaApmCtrlDataTransStatus_Object = MibTableColumn
saaApmCtrlDataTransStatus = _SaaApmCtrlDataTransStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 177, 1, 2, 1, 1, 6),
    _SaaApmCtrlDataTransStatus_Type()
)
saaApmCtrlDataTransStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    saaApmCtrlDataTransStatus.setStatus("current")
if mibBuilder.loadTexts:
    saaApmCtrlDataTransStatus.setDescription("This object indicates the status of the result transfer.")
_SaaApmCtrlStatus_Type = RowStatus
_SaaApmCtrlStatus_Object = MibTableColumn
saaApmCtrlStatus = _SaaApmCtrlStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 177, 1, 2, 1, 1, 7),
    _SaaApmCtrlStatus_Type()
)
saaApmCtrlStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    saaApmCtrlStatus.setStatus("current")
if mibBuilder.loadTexts:
    saaApmCtrlStatus.setDescription("saaApmControlScriptCfgURL is the only required object for this row to become 'active'. APM operations are created in one of two ways: 1) By setting this object to 'createAndGo' and supplying a values for saaApmControlScriptCfgURL as part of the same set operation. 2) By setting this object to 'createAndWait' and then supplying a value for saaApmControlScriptCfgURL via a different set operation. In the 'createAndGo' case, the row will transition to 'active' and the APM operation will start. In the 'createAndWait' case, a subsequent set operation will be required to transition the row to 'active' and start the APM operation. The APM operation cannot start until saaApmScriptCfgURL is set. Until the required object is set, the row will be 'notReady'. The APM operation can be started by setting this object to 'active'. The APM operation can be stopped by setting this object to 'notInService'. The APM operation can be deleted by setting this object to 'destroy'. saaApmCtrlStatus transitions from 'active' to 'notInService' if the saaApmOperLastStatus is changed to any error other than 'noError' and 'socketErr'.")


class _SaaApmCtrlNvgen_Type(TruthValue):
    """Custom type saaApmCtrlNvgen based on TruthValue"""
    defaultValue = 2


_SaaApmCtrlNvgen_Type.__name__ = "TruthValue"
_SaaApmCtrlNvgen_Object = MibTableColumn
saaApmCtrlNvgen = _SaaApmCtrlNvgen_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 177, 1, 2, 1, 1, 8),
    _SaaApmCtrlNvgen_Type()
)
saaApmCtrlNvgen.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    saaApmCtrlNvgen.setStatus("current")
if mibBuilder.loadTexts:
    saaApmCtrlNvgen.setDescription("This object is to allow or disallow the operation control info from being written to running-config. It cannot be set once the operation is 'active'.")
_SaaApmOper_ObjectIdentity = ObjectIdentity
saaApmOper = _SaaApmOper_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 177, 1, 3)
)
_SaaApmOperTable_Object = MibTable
saaApmOperTable = _SaaApmOperTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 177, 1, 3, 1)
)
if mibBuilder.loadTexts:
    saaApmOperTable.setStatus("current")
if mibBuilder.loadTexts:
    saaApmOperTable.setDescription("A list of Operational status for monitoring APM Operations. All the object in this table are updated after the completion of performance measurement cycle.")
_SaaApmOperEntry_Object = MibTableRow
saaApmOperEntry = _SaaApmOperEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 177, 1, 3, 1, 1)
)
if mibBuilder.loadTexts:
    saaApmOperEntry.setStatus("current")
if mibBuilder.loadTexts:
    saaApmOperEntry.setDescription("An entry containing the status information applicable to a particular APM operation.")
_SaaApmOperLastStartTime_Type = TimeStamp
_SaaApmOperLastStartTime_Object = MibTableColumn
saaApmOperLastStartTime = _SaaApmOperLastStartTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 177, 1, 3, 1, 1, 1),
    _SaaApmOperLastStartTime_Type()
)
saaApmOperLastStartTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    saaApmOperLastStartTime.setStatus("current")
if mibBuilder.loadTexts:
    saaApmOperLastStartTime.setDescription("This object represents the start time of the last performance measurement cycle for the application specified by saaApmCtrlScriptCfgURL object.")
_SaaApmOperLastEndTime_Type = TimeStamp
_SaaApmOperLastEndTime_Object = MibTableColumn
saaApmOperLastEndTime = _SaaApmOperLastEndTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 177, 1, 3, 1, 1, 2),
    _SaaApmOperLastEndTime_Type()
)
saaApmOperLastEndTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    saaApmOperLastEndTime.setStatus("current")
if mibBuilder.loadTexts:
    saaApmOperLastEndTime.setDescription("This object represents the end time of the last performance measurement cycle for the application specified by saaApmCtrlScriptCfgURL object.")
_SaaApmOperLastStatus_Type = SaaApmOperErrorCode
_SaaApmOperLastStatus_Object = MibTableColumn
saaApmOperLastStatus = _SaaApmOperLastStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 177, 1, 3, 1, 1, 3),
    _SaaApmOperLastStatus_Type()
)
saaApmOperLastStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    saaApmOperLastStatus.setStatus("current")
if mibBuilder.loadTexts:
    saaApmOperLastStatus.setDescription("This object is used to indicate status of the last measurement cycle.")
_CiscoSaaApmMIBNotifPrefix_ObjectIdentity = ObjectIdentity
ciscoSaaApmMIBNotifPrefix = _CiscoSaaApmMIBNotifPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 177, 2)
)
_CiscoSaaApmMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoSaaApmMIBNotifs = _CiscoSaaApmMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 177, 2, 0)
)
_CiscoSaaApmMIBConformance_ObjectIdentity = ObjectIdentity
ciscoSaaApmMIBConformance = _CiscoSaaApmMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 177, 3)
)
_CiscoSaaApmMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoSaaApmMIBCompliances = _CiscoSaaApmMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 177, 3, 1)
)
_CiscoSaaApmMIBGroups_ObjectIdentity = ObjectIdentity
ciscoSaaApmMIBGroups = _CiscoSaaApmMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 177, 3, 2)
)
saaApmCtrlEntry.registerAugmentions(
    ("CISCO-SAA-APM-MIB",
     "saaApmOperEntry")
)
saaApmOperEntry.setIndexNames(*saaApmCtrlEntry.getIndexNames())

# Managed Objects groups

ciscoSaaApmApplGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 177, 3, 2, 1)
)
ciscoSaaApmApplGroup.setObjects(
      *(("CISCO-SAA-APM-MIB", "saaApmApplMajorVersion"),
        ("CISCO-SAA-APM-MIB", "saaApmApplMinorVersion"),
        ("CISCO-SAA-APM-MIB", "saaApmApplMaxOper"),
        ("CISCO-SAA-APM-MIB", "saaApmApplFreeMemLowWaterMark"),
        ("CISCO-SAA-APM-MIB", "saaApmApplOperCapacity"))
)
if mibBuilder.loadTexts:
    ciscoSaaApmApplGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSaaApmApplGroup.setDescription("A collection of objects to provide the general information of SAA APM management.")

ciscoSaaApmCtrlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 177, 3, 2, 2)
)
ciscoSaaApmCtrlGroup.setObjects(
      *(("CISCO-SAA-APM-MIB", "saaApmCtrlScriptCfgURL"),
        ("CISCO-SAA-APM-MIB", "saaApmCtrlOwner"),
        ("CISCO-SAA-APM-MIB", "saaApmCtrlInitDataTrans"),
        ("CISCO-SAA-APM-MIB", "saaApmCtrlDataTransTime"),
        ("CISCO-SAA-APM-MIB", "saaApmCtrlDataTransStatus"),
        ("CISCO-SAA-APM-MIB", "saaApmCtrlStatus"),
        ("CISCO-SAA-APM-MIB", "saaApmCtrlNvgen"))
)
if mibBuilder.loadTexts:
    ciscoSaaApmCtrlGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSaaApmCtrlGroup.setDescription("A collection of objects to control the APM Operations.")

ciscoSaaApmOperGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 177, 3, 2, 3)
)
ciscoSaaApmOperGroup.setObjects(
      *(("CISCO-SAA-APM-MIB", "saaApmOperLastStartTime"),
        ("CISCO-SAA-APM-MIB", "saaApmOperLastEndTime"),
        ("CISCO-SAA-APM-MIB", "saaApmOperLastStatus"))
)
if mibBuilder.loadTexts:
    ciscoSaaApmOperGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSaaApmOperGroup.setDescription("A collection of objects to provide the operational status of APM Operations.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoSaaApmMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 177, 3, 1, 1)
)
ciscoSaaApmMIBCompliance.setObjects(
      *(("CISCO-SAA-APM-MIB", "ciscoSaaApmApplGroup"),
        ("CISCO-SAA-APM-MIB", "ciscoSaaApmCtrlGroup"),
        ("CISCO-SAA-APM-MIB", "ciscoSaaApmOperGroup"))
)
if mibBuilder.loadTexts:
    ciscoSaaApmMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSaaApmMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco SAA APM MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SAA-APM-MIB",
    **{"SaaApmOperErrorCode": SaaApmOperErrorCode,
       "SaaApmDataTransErrorCode": SaaApmDataTransErrorCode,
       "ciscoSaaApmMIB": ciscoSaaApmMIB,
       "ciscoSaaApmMIBObjects": ciscoSaaApmMIBObjects,
       "saaApmAppl": saaApmAppl,
       "saaApmApplMajorVersion": saaApmApplMajorVersion,
       "saaApmApplMinorVersion": saaApmApplMinorVersion,
       "saaApmApplMaxOper": saaApmApplMaxOper,
       "saaApmApplFreeMemLowWaterMark": saaApmApplFreeMemLowWaterMark,
       "saaApmApplOperCapacity": saaApmApplOperCapacity,
       "saaApmCtrl": saaApmCtrl,
       "saaApmCtrlTable": saaApmCtrlTable,
       "saaApmCtrlEntry": saaApmCtrlEntry,
       "saaApmCtrlIndex": saaApmCtrlIndex,
       "saaApmCtrlScriptCfgURL": saaApmCtrlScriptCfgURL,
       "saaApmCtrlOwner": saaApmCtrlOwner,
       "saaApmCtrlInitDataTrans": saaApmCtrlInitDataTrans,
       "saaApmCtrlDataTransTime": saaApmCtrlDataTransTime,
       "saaApmCtrlDataTransStatus": saaApmCtrlDataTransStatus,
       "saaApmCtrlStatus": saaApmCtrlStatus,
       "saaApmCtrlNvgen": saaApmCtrlNvgen,
       "saaApmOper": saaApmOper,
       "saaApmOperTable": saaApmOperTable,
       "saaApmOperEntry": saaApmOperEntry,
       "saaApmOperLastStartTime": saaApmOperLastStartTime,
       "saaApmOperLastEndTime": saaApmOperLastEndTime,
       "saaApmOperLastStatus": saaApmOperLastStatus,
       "ciscoSaaApmMIBNotifPrefix": ciscoSaaApmMIBNotifPrefix,
       "ciscoSaaApmMIBNotifs": ciscoSaaApmMIBNotifs,
       "ciscoSaaApmMIBConformance": ciscoSaaApmMIBConformance,
       "ciscoSaaApmMIBCompliances": ciscoSaaApmMIBCompliances,
       "ciscoSaaApmMIBCompliance": ciscoSaaApmMIBCompliance,
       "ciscoSaaApmMIBGroups": ciscoSaaApmMIBGroups,
       "ciscoSaaApmApplGroup": ciscoSaaApmApplGroup,
       "ciscoSaaApmCtrlGroup": ciscoSaaApmCtrlGroup,
       "ciscoSaaApmOperGroup": ciscoSaaApmOperGroup}
)
