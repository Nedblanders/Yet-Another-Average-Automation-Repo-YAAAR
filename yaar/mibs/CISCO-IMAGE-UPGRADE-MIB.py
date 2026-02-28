# SNMP MIB module (CISCO-IMAGE-UPGRADE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IMAGE-UPGRADE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:36:04 2026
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

(EntPhysicalIndexOrZero,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "EntPhysicalIndexOrZero")

(entPhysicalIndex,) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "entPhysicalIndex")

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

ciscoImageUpgradeMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 360)
)
if mibBuilder.loadTexts:
    ciscoImageUpgradeMIB.setRevisions(
        ("2011-03-28 00:00",
         "2008-03-18 00:00",
         "2007-07-18 00:00",
         "2006-12-21 00:00",
         "2004-01-20 00:00",
         "2003-11-04 00:00",
         "2003-10-28 00:00",
         "2003-07-11 00:00",
         "2003-07-08 00:00",
         "2003-06-01 00:00")
    )
if mibBuilder.loadTexts:
    ciscoImageUpgradeMIB.setLastUpdated("201103280000Z")
if mibBuilder.loadTexts:
    ciscoImageUpgradeMIB.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    ciscoImageUpgradeMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553 -NETS E-mail: cs-san@cisco.com")
if mibBuilder.loadTexts:
    ciscoImageUpgradeMIB.setDescription("This mib provides, objects to upgrade images on modules in the system, objects showing the status of the upgrade operation, and objects showing the type of images that could be run in the system. For example the modules could be Controller card, Line card .. etc. The system fills up the ciuImageVariableTable with the type of images the system can support. For performing an upgrade operation a management application must first read this table and use this info in other tables, as explained below. The ciuImageURITable table is also filled by the system and provides the image name presently running for each type of image in the system. The user is allowed to configure a new image name for each image type as listed in ciuImageVariableTable. The system would use this image on the particular module on the next reboot. The management application on deciding to do an upgrade operation must first check if an upgrade operation is already in progress in the system. This is done by reading the ciuUpgradeOpCommand and if it contains 'none', signifies that no other upgrade operation is in progress. Any other value, signifies that upgrade is in progress and a new upgrade operation is not allowed. To start an 'install' operation, first the user must perform a 'check' operation to do the version compatibility for the given set of image files (provided using the ciuImageLocInputTable) against the current system configuration. Only if the result of this operation is 'success' can the user proceed to do an install operation. The tables, ciuVersionCompChkTable, ciuUpgradeImageVersionTable, ciuUpgradeOpStatusTable, provide the result of the 'check' or 'install' operation performed using ciuUpgradeOpCommand. These tables are in addition to objects ciuUpgradeOpStatus, ciuUpgradeOpTimeStarted, ciuUpgradeOpTimeCompleted, ciuUpgradeOpStatusReason. The ciuUpgradeOpStatus object provides the status of the selected upgrade operation. An option is available for user to upgrade only some modules, provided using ciuUpgradeTargetTable. If this table is empty than an upgrade operation would be performed on all the modules in the system.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CiuImageVariableTypeName(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )

    if mibBuilder.loadTexts:
        description = "The type of image that the system can run. e.g. Let us say that the device has 3 image variables names - 'system', 'kickstart' and 'ilce'. This TC would, then be as follows: system kickstart ilce. "


# MIB Managed Objects in the order of their OIDs

_CiscoImageUpgradeMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoImageUpgradeMIBNotifs = _CiscoImageUpgradeMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 0)
)
_CiscoImageUpgradeMIBObjects_ObjectIdentity = ObjectIdentity
ciscoImageUpgradeMIBObjects = _CiscoImageUpgradeMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1)
)
_CiscoImageUpgradeConfig_ObjectIdentity = ObjectIdentity
ciscoImageUpgradeConfig = _CiscoImageUpgradeConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1)
)
_CiuTotalImageVariables_Type = Unsigned32
_CiuTotalImageVariables_Object = MibScalar
ciuTotalImageVariables = _CiuTotalImageVariables_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 1),
    _CiuTotalImageVariables_Type()
)
ciuTotalImageVariables.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciuTotalImageVariables.setStatus("current")
if mibBuilder.loadTexts:
    ciuTotalImageVariables.setDescription("Total number of image variables supported in the device at this time.")
_CiuImageVariableTable_Object = MibTable
ciuImageVariableTable = _CiuImageVariableTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 2)
)
if mibBuilder.loadTexts:
    ciuImageVariableTable.setStatus("current")
if mibBuilder.loadTexts:
    ciuImageVariableTable.setDescription("A table listing the image variable types that exist in the device. ")
_CiuImageVariableEntry_Object = MibTableRow
ciuImageVariableEntry = _CiuImageVariableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 2, 1)
)
ciuImageVariableEntry.setIndexNames(
    (0, "CISCO-IMAGE-UPGRADE-MIB", "ciuImageVariableName"),
)
if mibBuilder.loadTexts:
    ciuImageVariableEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciuImageVariableEntry.setDescription("A ciuImageVariableEntry entry. Each entry provides the image variable type existing in the device. ")
_CiuImageVariableName_Type = CiuImageVariableTypeName
_CiuImageVariableName_Object = MibTableColumn
ciuImageVariableName = _CiuImageVariableName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 2, 1, 1),
    _CiuImageVariableName_Type()
)
ciuImageVariableName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciuImageVariableName.setStatus("current")
if mibBuilder.loadTexts:
    ciuImageVariableName.setDescription("The type of image that the system can run. The value of this object depends on the underlying agent. e.g. Let us say that the device has 3 image variables names - 'system', 'kickstart' and 'ilce'. This table , then will list these 3 strings as entries such as follows: ciuImageVariableName system kickstart ilce The user can assign images (using ciuImageURITable) to these variables and the system will use the assigned values to boot. ")
_CiuImageURITable_Object = MibTable
ciuImageURITable = _CiuImageURITable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 3)
)
if mibBuilder.loadTexts:
    ciuImageURITable.setStatus("current")
if mibBuilder.loadTexts:
    ciuImageURITable.setDescription("A table listing the Universal Resource Identifier(URI) of images that are assigned to variables of the ciuImageVariableTable. In the example for ciuImageVariableTable, there are 3 image types. This table will list the names for those image types as follows - entPhysicalIndex ciuImageVariableName ciuImageURI 25 'system' m9200-ek9-mgz.1.0.bin 25 'kickstart' boot-1.0.bin 26 'ilce' linecard-1.0.bin In this example, the 'system' image name is 'm9200-ek9-mgz.1.0.bin', the 'ilce' image name is 'linecard-1.0.bin' and the 'kickstart' image name is 'boot-1.0.bin'. ")
_CiuImageURIEntry_Object = MibTableRow
ciuImageURIEntry = _CiuImageURIEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 3, 1)
)
ciuImageURIEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-IMAGE-UPGRADE-MIB", "ciuImageVariableName"),
)
if mibBuilder.loadTexts:
    ciuImageURIEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciuImageURIEntry.setDescription("A ciuImageURITable entry. Each entry provides the Image URI corresponding to this image variable name, identified by ciuImageVariableName, on this module identified by entPhysicalIndex. Each such module of the type PhysicalClass module(9), has an entry in entPhysicalTable in ENTITY-MIB, where that entry is identified by entPhysicalIndex. Only modules capable of running images, identified by ciuImageVariableName would have an entry in this table. ")
_CiuImageURI_Type = SnmpAdminString
_CiuImageURI_Object = MibTableColumn
ciuImageURI = _CiuImageURI_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 3, 1, 1),
    _CiuImageURI_Type()
)
ciuImageURI.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciuImageURI.setStatus("current")
if mibBuilder.loadTexts:
    ciuImageURI.setDescription("This object contains the string value of the image corresponding to ciuImageVariableName on this entity.")
_CiscoImageUpgradeOp_ObjectIdentity = ObjectIdentity
ciscoImageUpgradeOp = _CiscoImageUpgradeOp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 4)
)


class _CiuUpgradeOpCommand_Type(Integer32):
    """Custom type ciuUpgradeOpCommand based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("done", 2),
          ("install", 3),
          ("check", 4))
    )


_CiuUpgradeOpCommand_Type.__name__ = "Integer32"
_CiuUpgradeOpCommand_Object = MibScalar
ciuUpgradeOpCommand = _CiuUpgradeOpCommand_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 4, 1),
    _CiuUpgradeOpCommand_Type()
)
ciuUpgradeOpCommand.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciuUpgradeOpCommand.setStatus("current")
if mibBuilder.loadTexts:
    ciuUpgradeOpCommand.setDescription("The command to be executed. Note that it is possible for a system to support only a subset of these commands. If a command is unsupported, it will complete immediatly with the 'invalidOperation' error being reported in the ciuUpgradeOpStatus object. The 'check' must be performed first before 'install' command can be executed. If 'install' is performed first the operation would fail. So 'install' will be allowed only if a read of this object returns 'check' and the value of object ciuUpgradeOpStatus is 'success'. Also 'check' will be allowed only if a read of this object returns 'none'. Command Remarks none if this object is read without performing any operation listed above, 'none' would be returned. Also 'none' would be returned for a read operation if a cleanup of the previous upgrade operation is completed either through the issue of 'done' command or the maximum timeout of 5 minutes is elapsed. Setting this object to 'none', agent would return a success without any upgrade operation being performed. done if this object returns any value other than 'none', then setting this to 'done' would do the required cleanup of previous upgrade operation and make the system ready for any new upgrade operation. This is needed because the system maintains the status of the previous upgrade operation for a maximum time of 5 minutes before it does the cleanup. During this period no new upgrade operation is allowed. install for all the physical entities listed in the ciuUpgradeTargetTable perform the required upgrade operation listed in that table. However the upgrade operation for a module would not be done if the current running image and the image to be upgraded given as an input through the ciuImageLocInputTable are the same. check check the version compatibility for the given set of image files against the current system configuration. ")


class _CiuUpgradeOpStatus_Type(Integer32):
    """Custom type ciuUpgradeOpStatus based on Integer32"""
    defaultValue = 1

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
              10)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("invalidOperation", 2),
          ("failure", 3),
          ("inProgress", 4),
          ("success", 5),
          ("abortInProgress", 6),
          ("abortSuccess", 7),
          ("abortFailed", 8),
          ("successReset", 9),
          ("fsUpgReset", 10))
    )


_CiuUpgradeOpStatus_Type.__name__ = "Integer32"
_CiuUpgradeOpStatus_Object = MibScalar
ciuUpgradeOpStatus = _CiuUpgradeOpStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 4, 2),
    _CiuUpgradeOpStatus_Type()
)
ciuUpgradeOpStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciuUpgradeOpStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciuUpgradeOpStatus.setDescription("The status of the specified operation. none(1) - no operation was performed. invalidOperation(2) - the selected operation is not supported. failure(3) - the selected operation has failed. inProgress(4) - specified operation is active. success(5) - specified operation has completed successfully. abortInProgress(6) - abort in progress. abortSuccess(7) - abort operation successful. abortFailed(8) - abort failed. successReset(9) - specified operation has completed successfully and the system will reset. fsUpgReset(10) - fabric switch upgrade reset.")


class _CiuUpgradeOpNotifyOnCompletion_Type(TruthValue):
    """Custom type ciuUpgradeOpNotifyOnCompletion based on TruthValue"""
    defaultValue = 2


_CiuUpgradeOpNotifyOnCompletion_Type.__name__ = "TruthValue"
_CiuUpgradeOpNotifyOnCompletion_Object = MibScalar
ciuUpgradeOpNotifyOnCompletion = _CiuUpgradeOpNotifyOnCompletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 4, 3),
    _CiuUpgradeOpNotifyOnCompletion_Type()
)
ciuUpgradeOpNotifyOnCompletion.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciuUpgradeOpNotifyOnCompletion.setStatus("current")
if mibBuilder.loadTexts:
    ciuUpgradeOpNotifyOnCompletion.setDescription("Specifies whether or not a notification should be generated on the completion of an operation. If 'true', ciuUpgradeOpCompletionNotify will be generated, else if 'false' it would not be. It is the responsibility of the management entity to ensure that the SNMP administrative model is configured in such a way as to allow the notification to be delivered. This object can only be modified alongwith ciuUpgradeOpCommand object.This object returns default value when ciuUpgradeOpCommand object contains 'none'. To SET this object a multivarbind set containing this object and ciuUpgradeOpCommand must be done in the same PDU for the operation to succeed.")
_CiuUpgradeOpTimeStarted_Type = TimeStamp
_CiuUpgradeOpTimeStarted_Object = MibScalar
ciuUpgradeOpTimeStarted = _CiuUpgradeOpTimeStarted_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 4, 4),
    _CiuUpgradeOpTimeStarted_Type()
)
ciuUpgradeOpTimeStarted.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciuUpgradeOpTimeStarted.setStatus("current")
if mibBuilder.loadTexts:
    ciuUpgradeOpTimeStarted.setDescription("Specifies the time the upgrade operation was started. This object would return 0 if ciuUpgradeOpCommand contains 'none'.")
_CiuUpgradeOpTimeCompleted_Type = TimeStamp
_CiuUpgradeOpTimeCompleted_Object = MibScalar
ciuUpgradeOpTimeCompleted = _CiuUpgradeOpTimeCompleted_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 4, 5),
    _CiuUpgradeOpTimeCompleted_Type()
)
ciuUpgradeOpTimeCompleted.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciuUpgradeOpTimeCompleted.setStatus("current")
if mibBuilder.loadTexts:
    ciuUpgradeOpTimeCompleted.setDescription("Specifies the time the upgrade operation completed. This object would return 0 if ciuUpgradeOpCommand contains 'none'. ")


class _CiuUpgradeOpAbort_Type(TruthValue):
    """Custom type ciuUpgradeOpAbort based on TruthValue"""
    defaultValue = 2


_CiuUpgradeOpAbort_Type.__name__ = "TruthValue"
_CiuUpgradeOpAbort_Object = MibScalar
ciuUpgradeOpAbort = _CiuUpgradeOpAbort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 4, 6),
    _CiuUpgradeOpAbort_Type()
)
ciuUpgradeOpAbort.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciuUpgradeOpAbort.setStatus("current")
if mibBuilder.loadTexts:
    ciuUpgradeOpAbort.setDescription("Provides the means to abort an operation. If this object is set to 'true' when an upgrade operation is in progress and the corresponding instance of ciuUpgradeOpCommand has the value 'install' or 'check', then the operation will be aborted. Setting this object to 'true' when ciuUpgradeOpCommand has a different value other than 'install' or 'check' will fail. If retrieved, this object always has the value 'false'. ")
_CiuUpgradeOpStatusReason_Type = SnmpAdminString
_CiuUpgradeOpStatusReason_Object = MibScalar
ciuUpgradeOpStatusReason = _CiuUpgradeOpStatusReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 4, 7),
    _CiuUpgradeOpStatusReason_Type()
)
ciuUpgradeOpStatusReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciuUpgradeOpStatusReason.setStatus("current")
if mibBuilder.loadTexts:
    ciuUpgradeOpStatusReason.setDescription("Specifies the description of the cause of 'failed' state of the object 'ciuUpgradeOpStatus'. This object would be a null string if value of 'ciuUpgradeOpStatus' is anything other than 'failure'.")


class _CiuUpgradeOpLastCommand_Type(Integer32):
    """Custom type ciuUpgradeOpLastCommand based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("done", 2),
          ("install", 3),
          ("check", 4))
    )


_CiuUpgradeOpLastCommand_Type.__name__ = "Integer32"
_CiuUpgradeOpLastCommand_Object = MibScalar
ciuUpgradeOpLastCommand = _CiuUpgradeOpLastCommand_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 4, 8),
    _CiuUpgradeOpLastCommand_Type()
)
ciuUpgradeOpLastCommand.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciuUpgradeOpLastCommand.setStatus("current")
if mibBuilder.loadTexts:
    ciuUpgradeOpLastCommand.setDescription("This object indicates previous OpCommand value. It will be updated after new OpCommand is set and delivered to upgrade process. 'none' if this object is read without performing any operation listed above, 'none' would be returned. Also 'none' would be returned for a read operation if a cleanup of the previous upgrade operation is completed either through the issue of 'done' command or the maximum timeout of 5 minutes is elapsed. Setting this object to 'none', agent would return a success without any upgrade operation being performed. 'done' if this object returns any value other than 'none', then setting this to 'done' would do the required cleanup of previous upgrade operation and make the system ready for any new upgrade operation. This is needed because the system maintains the status of the previous upgrade operation for a maximum time of 5 minutes before it does the cleanup. During this period no new upgrade operation is allowed. 'install' perform the required upgrade operation listed in ciuUpgradeTargetTable table. However the upgrade operation for a module would not be done if the current running image and the image to be upgraded given as an input through the ciuImageLocInputTable are the same. 'check' check the version compatibility for the given set of image files against the current system configuration.")


class _CiuUpgradeOpLastStatus_Type(Integer32):
    """Custom type ciuUpgradeOpLastStatus based on Integer32"""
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
              10)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("invalidOperation", 2),
          ("failure", 3),
          ("inProgress", 4),
          ("success", 5),
          ("abortInProgress", 6),
          ("abortSuccess", 7),
          ("abortFailed", 8),
          ("successReset", 9),
          ("fsUpgReset", 10))
    )


_CiuUpgradeOpLastStatus_Type.__name__ = "Integer32"
_CiuUpgradeOpLastStatus_Object = MibScalar
ciuUpgradeOpLastStatus = _CiuUpgradeOpLastStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 4, 9),
    _CiuUpgradeOpLastStatus_Type()
)
ciuUpgradeOpLastStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciuUpgradeOpLastStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciuUpgradeOpLastStatus.setDescription("This object indicates previous OpStatus value. It will be updated after new OpCommand is set and delivered to upgrade process. 'none' - no operation was performed. 'invalidOperation' - the selected operation is not supported. 'failure' - the selected operation has failed. 'inProgress' - specified operation is active. 'success' - specified operation has completed successfully. 'abortInProgress' - abort in progress. 'abortSuccess' - abort operation successful. 'abortFailed' - abort failed. 'successReset' - specified operation has completed successfully and the system will reset. 'fsUpgReset' - fabric switch upgrade reset.")
_CiuUpgradeOpLastStatusReason_Type = SnmpAdminString
_CiuUpgradeOpLastStatusReason_Object = MibScalar
ciuUpgradeOpLastStatusReason = _CiuUpgradeOpLastStatusReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 4, 10),
    _CiuUpgradeOpLastStatusReason_Type()
)
ciuUpgradeOpLastStatusReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciuUpgradeOpLastStatusReason.setStatus("current")
if mibBuilder.loadTexts:
    ciuUpgradeOpLastStatusReason.setDescription("This object indicates the previous OpStatusReason value. It will be updated after new OpCommand is set and delivered to upgrade process.")
_CiuUpgradeJobStatusNotifyOnCompletion_Type = TruthValue
_CiuUpgradeJobStatusNotifyOnCompletion_Object = MibScalar
ciuUpgradeJobStatusNotifyOnCompletion = _CiuUpgradeJobStatusNotifyOnCompletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 4, 11),
    _CiuUpgradeJobStatusNotifyOnCompletion_Type()
)
ciuUpgradeJobStatusNotifyOnCompletion.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciuUpgradeJobStatusNotifyOnCompletion.setStatus("current")
if mibBuilder.loadTexts:
    ciuUpgradeJobStatusNotifyOnCompletion.setDescription("This object specifies whether or not ciuUpgradeJobStatusCompletionNotify notification should be generated on the completion of an operation. If 'true', ciuUpgradeJobStatusCompletionNotify will be generated, else if 'false' it would not be.")
_CiuUpgradeTargetTable_Object = MibTable
ciuUpgradeTargetTable = _CiuUpgradeTargetTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 5)
)
if mibBuilder.loadTexts:
    ciuUpgradeTargetTable.setStatus("current")
if mibBuilder.loadTexts:
    ciuUpgradeTargetTable.setDescription("A table listing the modules and the type of upgrade operation to be performed on these modules. ")
_CiuUpgradeTargetEntry_Object = MibTableRow
ciuUpgradeTargetEntry = _CiuUpgradeTargetEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 5, 1)
)
ciuUpgradeTargetEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    ciuUpgradeTargetEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciuUpgradeTargetEntry.setDescription("Each entry provides the module that needs to be upgraded and the type of operation that needs to be performed on this module. The upgrade operation, selected using the object 'ciuUpgradeOpCommand', would be performed on each and every module represented by an entry in this table. Each such module of the type PhysicalClass module(9), has an entry in entPhysicalTable in ENTITY-MIB, where that entry is identified by entPhysicalIndex. Only modules capable of running images, identified by ciuImageVariableName would have an entry in this table. This table cannot be modified when ciuUpgradeOpCommand object contains value other than 'none'. ")


class _CiuUpgradeTargetAction_Type(Integer32):
    """Custom type ciuUpgradeTargetAction based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("image", 1),
          ("bios", 2),
          ("loader", 3),
          ("bootrom", 4))
    )


_CiuUpgradeTargetAction_Type.__name__ = "Integer32"
_CiuUpgradeTargetAction_Object = MibTableColumn
ciuUpgradeTargetAction = _CiuUpgradeTargetAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 5, 1, 1),
    _CiuUpgradeTargetAction_Type()
)
ciuUpgradeTargetAction.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciuUpgradeTargetAction.setStatus("current")
if mibBuilder.loadTexts:
    ciuUpgradeTargetAction.setDescription("The type of operation to be performed on this module. image - upgrade image. bios - upgrade bios. loader - upgrade loader.loader is the program that loads and starts the operating system bootrom - upgrade boot rom This object cannot be modified while the corresponding value of ciuUpgradeTargetEntryStatus is equal to 'active'. It is okay to support only a subset of the enums defined above. ")
_CiuUpgradeTargetEntryStatus_Type = RowStatus
_CiuUpgradeTargetEntryStatus_Object = MibTableColumn
ciuUpgradeTargetEntryStatus = _CiuUpgradeTargetEntryStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 5, 1, 2),
    _CiuUpgradeTargetEntryStatus_Type()
)
ciuUpgradeTargetEntryStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciuUpgradeTargetEntryStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciuUpgradeTargetEntryStatus.setDescription("The status of this table entry. A multivarbind set containing this object and ciuUpgradeTargetAction must be done in the same PDU for the operation to succeed. ")
_CiuImageLocInputTable_Object = MibTable
ciuImageLocInputTable = _CiuImageLocInputTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 6)
)
if mibBuilder.loadTexts:
    ciuImageLocInputTable.setStatus("current")
if mibBuilder.loadTexts:
    ciuImageLocInputTable.setDescription("A table listing the URI of the images that need to be upgraded. ")
_CiuImageLocInputEntry_Object = MibTableRow
ciuImageLocInputEntry = _CiuImageLocInputEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 6, 1)
)
ciuImageLocInputEntry.setIndexNames(
    (0, "CISCO-IMAGE-UPGRADE-MIB", "ciuImageVariableName"),
)
if mibBuilder.loadTexts:
    ciuImageLocInputEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciuImageLocInputEntry.setDescription("Each entry provides the image location URI that need to be upgraded. This table cannot be modified if ciuUpgradeOpCommand object contains any value other than 'none' ")


class _CiuImageLocInputURI_Type(SnmpAdminString):
    """Custom type ciuImageLocInputURI based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CiuImageLocInputURI_Type.__name__ = "SnmpAdminString"
_CiuImageLocInputURI_Object = MibTableColumn
ciuImageLocInputURI = _CiuImageLocInputURI_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 6, 1, 1),
    _CiuImageLocInputURI_Type()
)
ciuImageLocInputURI.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciuImageLocInputURI.setStatus("current")
if mibBuilder.loadTexts:
    ciuImageLocInputURI.setDescription("An ASCII string specifying the system image location. For example the string could be 'bootflash:file1'. This object cannot be modified while the corresponding value of ciuImageLocInputEntryStatus is equal to 'active'. ")
_CiuImageLocInputEntryStatus_Type = RowStatus
_CiuImageLocInputEntryStatus_Object = MibTableColumn
ciuImageLocInputEntryStatus = _CiuImageLocInputEntryStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 6, 1, 2),
    _CiuImageLocInputEntryStatus_Type()
)
ciuImageLocInputEntryStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciuImageLocInputEntryStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciuImageLocInputEntryStatus.setDescription("The status of this table entry. ")
_CiuVersionCompChkTable_Object = MibTable
ciuVersionCompChkTable = _CiuVersionCompChkTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 7)
)
if mibBuilder.loadTexts:
    ciuVersionCompChkTable.setStatus("current")
if mibBuilder.loadTexts:
    ciuVersionCompChkTable.setDescription("A table showing the result of the version compatibility check operation performed in response to the option 'check' selected for ciuUpgradeOpCommand. The table would be emptied out once the value of ciuUpgradeOpCommand object is 'none'. ")
_CiuVersionCompChkEntry_Object = MibTableRow
ciuVersionCompChkEntry = _CiuVersionCompChkEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 7, 1)
)
ciuVersionCompChkEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    ciuVersionCompChkEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciuVersionCompChkEntry.setDescription("An entry containing the results of the version compatibility check operation performed on each module, identified by entPhysicalIndex. Each such module of the type PhysicalClass module(9), has an entry in entPhysicalTable in ENTITY-MIB, where that entry is identified by entPhysicalIndex. Only modules capable of running images, identified by ciuImageVariableName would have an entry in this table. ")
_CiuVersionCompImageSame_Type = TruthValue
_CiuVersionCompImageSame_Object = MibTableColumn
ciuVersionCompImageSame = _CiuVersionCompImageSame_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 7, 1, 1),
    _CiuVersionCompImageSame_Type()
)
ciuVersionCompImageSame.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciuVersionCompImageSame.setStatus("current")
if mibBuilder.loadTexts:
    ciuVersionCompImageSame.setDescription(" Specifies whether for this module the image provided by the user for upgrade is same as the current running image. ")
_CiuVersionCompUpgradable_Type = TruthValue
_CiuVersionCompUpgradable_Object = MibTableColumn
ciuVersionCompUpgradable = _CiuVersionCompUpgradable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 7, 1, 2),
    _CiuVersionCompUpgradable_Type()
)
ciuVersionCompUpgradable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciuVersionCompUpgradable.setStatus("current")
if mibBuilder.loadTexts:
    ciuVersionCompUpgradable.setDescription(" Specifies whether the set of images provided in ciuImageLocInputTable are compatible with each other as far as this module is concerned. If 'true' the set of images provided are compatible and can be run on this module else they are not compatible. This module would not come up if it is booted with a uncompatible set of image. ")


class _CiuVersionCompUpgradeAction_Type(Integer32):
    """Custom type ciuVersionCompUpgradeAction based on Integer32"""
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
              8)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("other", 2),
          ("rollingUpgrade", 3),
          ("switchOverReset", 4),
          ("reset", 5),
          ("copy", 6),
          ("notApplicable", 7),
          ("plugin", 8))
    )


_CiuVersionCompUpgradeAction_Type.__name__ = "Integer32"
_CiuVersionCompUpgradeAction_Object = MibTableColumn
ciuVersionCompUpgradeAction = _CiuVersionCompUpgradeAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 7, 1, 3),
    _CiuVersionCompUpgradeAction_Type()
)
ciuVersionCompUpgradeAction.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciuVersionCompUpgradeAction.setStatus("current")
if mibBuilder.loadTexts:
    ciuVersionCompUpgradeAction.setDescription(" Specifies the type of upgrade action that would be performed on this module if ciuUpgradeOpCommand were set to 'install' or to 'check'. none(1) : is no upgrade action. other(2) : actions other than defined here rollingUpgrade(3) : modules would be upgraded one at a time. switchOverReset(4): all the modules would be reset after a switchover happens at the same time. reset(5) : all the modules would be reset without or before a switchover. copy(6) : then image upgrade would not be done, but only bios/loader/bootrom would be updated and will take effect on next reload. notApplicable(7) : upgrade action is not possible because image is not upgradable. plugin(8) : upgrading plugin only instead of full image.")
_CiuVersionCompUpgradeBios_Type = TruthValue
_CiuVersionCompUpgradeBios_Object = MibTableColumn
ciuVersionCompUpgradeBios = _CiuVersionCompUpgradeBios_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 7, 1, 4),
    _CiuVersionCompUpgradeBios_Type()
)
ciuVersionCompUpgradeBios.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciuVersionCompUpgradeBios.setStatus("current")
if mibBuilder.loadTexts:
    ciuVersionCompUpgradeBios.setDescription(" Specifies whether the BIOS will be upgraded. If 'true' the bios would be upgraded else it would not.")
_CiuVersionCompUpgradeBootrom_Type = TruthValue
_CiuVersionCompUpgradeBootrom_Object = MibTableColumn
ciuVersionCompUpgradeBootrom = _CiuVersionCompUpgradeBootrom_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 7, 1, 5),
    _CiuVersionCompUpgradeBootrom_Type()
)
ciuVersionCompUpgradeBootrom.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciuVersionCompUpgradeBootrom.setStatus("current")
if mibBuilder.loadTexts:
    ciuVersionCompUpgradeBootrom.setDescription(" Specifies whether the bootrom will be upgraded. If 'true' the bootrom would be upgraded else it would not.")
_CiuVersionCompUpgradeLoader_Type = TruthValue
_CiuVersionCompUpgradeLoader_Object = MibTableColumn
ciuVersionCompUpgradeLoader = _CiuVersionCompUpgradeLoader_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 7, 1, 6),
    _CiuVersionCompUpgradeLoader_Type()
)
ciuVersionCompUpgradeLoader.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciuVersionCompUpgradeLoader.setStatus("current")
if mibBuilder.loadTexts:
    ciuVersionCompUpgradeLoader.setDescription(" Specifies whether the loader will be upgraded. If 'true' the loader would be upgraded else it would not.")


class _CiuVersionCompUpgradeImpact_Type(Integer32):
    """Custom type ciuVersionCompUpgradeImpact based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("nonDisruptive", 2),
          ("disruptive", 3),
          ("notApplicable", 4))
    )


_CiuVersionCompUpgradeImpact_Type.__name__ = "Integer32"
_CiuVersionCompUpgradeImpact_Object = MibTableColumn
ciuVersionCompUpgradeImpact = _CiuVersionCompUpgradeImpact_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 7, 1, 7),
    _CiuVersionCompUpgradeImpact_Type()
)
ciuVersionCompUpgradeImpact.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciuVersionCompUpgradeImpact.setStatus("current")
if mibBuilder.loadTexts:
    ciuVersionCompUpgradeImpact.setDescription(" Specifies the impact of the upgrade operation that would have on this module. other(1) : reasons other than defined here nonDisruptive(2): this module would be upgraded without disruption of traffic. disruptive(3) : this module would be upgraded with disruption of traffic. notApplicable(4): upgrade is not possible because image is not upgradable. ")
_CiuVersionCompUpgradeReason_Type = SnmpAdminString
_CiuVersionCompUpgradeReason_Object = MibTableColumn
ciuVersionCompUpgradeReason = _CiuVersionCompUpgradeReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 7, 1, 8),
    _CiuVersionCompUpgradeReason_Type()
)
ciuVersionCompUpgradeReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciuVersionCompUpgradeReason.setStatus("current")
if mibBuilder.loadTexts:
    ciuVersionCompUpgradeReason.setDescription("This object would give the reason for the following cases: 1)value of object ciuVersionCompUpgradable is 'false' then it would give the reason why the module is not upgradable. 2)the value of object ciuversionCompUpgradeAction is either 'switchOverReset' or 'reset' and value of object ciuVersionCompUpgradable is 'true'. 3)the value of object ciuVersionCompUpgradeImpact is 'disruptive' and value of objects, ciuVersionCompUpgradable is 'true' and ciuversionCompUpgradeAction is neither 'switchOverReset' nor 'reset. This object would have the reason in the above listed order. It would be a null string for all the other values of the above mentioned objects. ")
_CiuUpgradeImageVersionTable_Object = MibTable
ciuUpgradeImageVersionTable = _CiuUpgradeImageVersionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 8)
)
if mibBuilder.loadTexts:
    ciuUpgradeImageVersionTable.setStatus("current")
if mibBuilder.loadTexts:
    ciuUpgradeImageVersionTable.setDescription("A table showing the current version of images running on the modules and the images they would be upgraded with. The table would be emptied out once the value of ciuUpgradeOpCommand object is 'none'. This table becomes valid when value of ciuUpgradeOpStatus is 'success' in response to 'check' operation selected using ciuUpgradeOpCommand. ")
_CiuUpgradeImageVersionEntry_Object = MibTableRow
ciuUpgradeImageVersionEntry = _CiuUpgradeImageVersionEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 8, 1)
)
ciuUpgradeImageVersionEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeImageVersionIndex"),
)
if mibBuilder.loadTexts:
    ciuUpgradeImageVersionEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciuUpgradeImageVersionEntry.setDescription("An entry containing the current version of image running on a particular module and the images they would be upgraded with. An ciuUpgradeImageVersionVarName identifies the type of software running on this module, identified by entPhysicalIndex. It is possible that the same module, identified by entPhysicalIndex, can run multiple instances of the software type identified by ciuUpgradeImageVersionVarName. Each such module of the type PhysicalClass module(9), has an entry in entPhysicalTable in ENTITY-MIB, where that entry is identified by entPhysicalIndex. Only modules capable of running images, identified by ciuImageVariableName would have an entry in this table. ")
_CiuUpgradeImageVersionIndex_Type = Unsigned32
_CiuUpgradeImageVersionIndex_Object = MibTableColumn
ciuUpgradeImageVersionIndex = _CiuUpgradeImageVersionIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 8, 1, 1),
    _CiuUpgradeImageVersionIndex_Type()
)
ciuUpgradeImageVersionIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciuUpgradeImageVersionIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciuUpgradeImageVersionIndex.setDescription("This is an arbitrary integer which uniquely identifies different rows which have the same value of entPhysicalIndex.")
_CiuUpgradeImageVersionVarName_Type = CiuImageVariableTypeName
_CiuUpgradeImageVersionVarName_Object = MibTableColumn
ciuUpgradeImageVersionVarName = _CiuUpgradeImageVersionVarName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 8, 1, 2),
    _CiuUpgradeImageVersionVarName_Type()
)
ciuUpgradeImageVersionVarName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciuUpgradeImageVersionVarName.setStatus("current")
if mibBuilder.loadTexts:
    ciuUpgradeImageVersionVarName.setDescription("The type of image on this module. ")


class _CiuUpgradeImageVersionRunning_Type(SnmpAdminString):
    """Custom type ciuUpgradeImageVersionRunning based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CiuUpgradeImageVersionRunning_Type.__name__ = "SnmpAdminString"
_CiuUpgradeImageVersionRunning_Object = MibTableColumn
ciuUpgradeImageVersionRunning = _CiuUpgradeImageVersionRunning_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 8, 1, 3),
    _CiuUpgradeImageVersionRunning_Type()
)
ciuUpgradeImageVersionRunning.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciuUpgradeImageVersionRunning.setStatus("current")
if mibBuilder.loadTexts:
    ciuUpgradeImageVersionRunning.setDescription("An ASCII string specifying the running image version. ")


class _CiuUpgradeImageVersionNew_Type(SnmpAdminString):
    """Custom type ciuUpgradeImageVersionNew based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CiuUpgradeImageVersionNew_Type.__name__ = "SnmpAdminString"
_CiuUpgradeImageVersionNew_Object = MibTableColumn
ciuUpgradeImageVersionNew = _CiuUpgradeImageVersionNew_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 8, 1, 4),
    _CiuUpgradeImageVersionNew_Type()
)
ciuUpgradeImageVersionNew.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciuUpgradeImageVersionNew.setStatus("current")
if mibBuilder.loadTexts:
    ciuUpgradeImageVersionNew.setDescription("An ASCII string specifying what the new image version would be after an upgrade. ")
_CiuUpgradeImageVersionUpgReqd_Type = TruthValue
_CiuUpgradeImageVersionUpgReqd_Object = MibTableColumn
ciuUpgradeImageVersionUpgReqd = _CiuUpgradeImageVersionUpgReqd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 8, 1, 5),
    _CiuUpgradeImageVersionUpgReqd_Type()
)
ciuUpgradeImageVersionUpgReqd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciuUpgradeImageVersionUpgReqd.setStatus("current")
if mibBuilder.loadTexts:
    ciuUpgradeImageVersionUpgReqd.setDescription(" Specifies whether an upgrade is required for this software component, identified by entPhysicalIndex and ciuUpgradeImageVersionVarName. If the value of objects ciuUpgradeImageVersionRunning and ciuUpgradeImageVersionNew are same then the value of this object would be 'false' else it would be 'true'. If 'true' then this software component, identified by ciuUpgradeImageVersionVarName needs to be upgraded else it would not.")
_CiuUpgradeOpStatusTable_Object = MibTable
ciuUpgradeOpStatusTable = _CiuUpgradeOpStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 9)
)
if mibBuilder.loadTexts:
    ciuUpgradeOpStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    ciuUpgradeOpStatusTable.setDescription("A table showing the result of the upgrade operation selected from ciuUpgradeOpCommand in ciuUpgradeOpTable. The table would be emptied out once the value of ciuUpgradeOpCommand object is 'none'. ")
_CiuUpgradeOpStatusEntry_Object = MibTableRow
ciuUpgradeOpStatusEntry = _CiuUpgradeOpStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 9, 1)
)
ciuUpgradeOpStatusEntry.setIndexNames(
    (0, "CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeOpStatusOperIndex"),
)
if mibBuilder.loadTexts:
    ciuUpgradeOpStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciuUpgradeOpStatusEntry.setDescription("An entry containing the status of the upgrade operation. ")
_CiuUpgradeOpStatusOperIndex_Type = Unsigned32
_CiuUpgradeOpStatusOperIndex_Object = MibTableColumn
ciuUpgradeOpStatusOperIndex = _CiuUpgradeOpStatusOperIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 9, 1, 1),
    _CiuUpgradeOpStatusOperIndex_Type()
)
ciuUpgradeOpStatusOperIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciuUpgradeOpStatusOperIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciuUpgradeOpStatusOperIndex.setDescription("This is an arbitrary integer which identifies uniquely an entry in this table. ")


class _CiuUpgradeOpStatusOperation_Type(Integer32):
    """Custom type ciuUpgradeOpStatusOperation based on Integer32"""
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
              11,
              12,
              13,
              14,
              15,
              16,
              17,
              18,
              19,
              20,
              21,
              22,
              23,
              24,
              25,
              26,
              27,
              28,
              29,
              30,
              31,
              32,
              33,
              34,
              35)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("other", 2),
          ("copy", 3),
          ("verify", 4),
          ("versionExtraction", 5),
          ("imageSync", 6),
          ("configSync", 7),
          ("preUpgrade", 8),
          ("forceDownload", 9),
          ("moduleOnline", 10),
          ("hitlessLCUpgrade", 11),
          ("hitfulLCUpgrade", 12),
          ("unusedBootvar", 13),
          ("convertStartUp", 14),
          ("looseIncompatibility", 15),
          ("haSeqNumMismatch", 16),
          ("unknownModuleOnline", 17),
          ("recommendedAction", 18),
          ("recoveryAction", 19),
          ("remainingAction", 20),
          ("additionalInfo", 21),
          ("settingBootvars", 22),
          ("informLcmFsUpg", 23),
          ("sysmgrSaveRuntimeStateAndSuccessReset", 24),
          ("kexecLoadUpgImages", 25),
          ("fsUpgCleanup", 26),
          ("saveMtsState", 27),
          ("fsUpgBegin", 28),
          ("lcWarmBootStatus", 29),
          ("waitStateVerificationStatus", 30),
          ("informLcmFsUpgExternalLc", 31),
          ("externalLcWarmBootStatus", 32),
          ("total", 33),
          ("compactFlashTcamSanity", 34),
          ("systemPreupgradeBegin", 35))
    )


_CiuUpgradeOpStatusOperation_Type.__name__ = "Integer32"
_CiuUpgradeOpStatusOperation_Object = MibTableColumn
ciuUpgradeOpStatusOperation = _CiuUpgradeOpStatusOperation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 9, 1, 2),
    _CiuUpgradeOpStatusOperation_Type()
)
ciuUpgradeOpStatusOperation.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciuUpgradeOpStatusOperation.setStatus("current")
if mibBuilder.loadTexts:
    ciuUpgradeOpStatusOperation.setDescription("Specifies the operation that is currently in progress or completed in response to the ciuUpgradeOpCommand. 'unknown' - operation status unknown. 'other' - operation status other than defined here. 'copy' - the image is being copied from ciuUpgradeOpStatusSrcImageLoc to ciuUpgradeOpStatusDestImageLoc. 'verify' - copied images are being verified for checksum and input consistency. 'versionExtraction' - extracting the version info from image. 'imageSync' - Syncing image to the standby supervisor, if standby supervisor exists. 'configSync' - saving running configuration to startup configuration and syncing it to standby supervisor, if it exists. 'preUpgrade' - Upgrading Bios/loader/bootrom 'forceDownload' - This module is being force downloaded. 'moduleOnline' - waiting for this module to come online 'hitlessLCUpgrade' - Upgrading hitless 'hitfulLCUpgrade' - Upgrading hitful 'unusedBootvar' - The image variable name type supplied as input for upgrade operation is unused. 'convertStartUp' - converting the startup config. 'looseIncompatibility' - incomplete support for current running config in the new image. 'haSeqNumMismatch' - High availability sequence number mismatch, so the module will be power cycled. 'unknownModuleOnline' - this module was powered down before switchover and has now come online. 'recommendedAction' - Specifies the recommended action if upgrading operation fails. If this object value is 'recommendedAction' then the object 'ciuUpgradeOpStatusSrcImageLoc' would contain the string specifying the recommended action. 'recoveryAction' - Specifies that installer is doing a recovery because of install failure. If this object value is 'recoveryAction' then the object 'ciuUpgradeOpStatusSrcImageLoc' would contain the string specifying the recovery action. 'remainingAction' - Specifies the remaining actions that have not been performed due to install failure. If this object value is 'remainingAction' then the object 'ciuUpgradeOpStatusSrcImageLoc' would contain the information about the remaining actions. 'additionalInfo' - Specifies the additional info the installer conveys to the user. If this object value is 'additionalInfo' then the object 'ciuUpgradeOpStatusSrcImageLoc' would contain the information. 'settingBootvars' - setting the boot variables. 'informLcmFsUpg' - save linecard runtime state. 'sysmgrSaveRuntimeStateAndSuccessReset' - save supervisor runtime state and terminate all services. 'kexecLoadUpgImages' - load upgrade images into memory. 'fsUpgCleanup' - cleanup file system for upgrade. 'saveMtsState' - saving persistent transaction messages. 'fsUpgBegin' - notify services that upgrade is about to begin. 'lcWarmBootStatus' - linecard upgrade status. 'waitStateVerificationStatus' - supervisor state verification with the new image. 'informLcmFsUpgExternalLc' - save external linecard runtime state. 'externalLcWarmBootStatus' - external linecard upgrade status. 'total' - total. 'compactFlashTcamSanity' - compact flash and TCAM sanity test. 'systemPreupgradeBegin' - notify services of beginning of upgrade. ")
_CiuUpgradeOpStatusModule_Type = EntPhysicalIndexOrZero
_CiuUpgradeOpStatusModule_Object = MibTableColumn
ciuUpgradeOpStatusModule = _CiuUpgradeOpStatusModule_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 9, 1, 3),
    _CiuUpgradeOpStatusModule_Type()
)
ciuUpgradeOpStatusModule.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciuUpgradeOpStatusModule.setStatus("current")
if mibBuilder.loadTexts:
    ciuUpgradeOpStatusModule.setDescription("The physical entity of the module for which this status is being shown. For example such an entity is one of the type PhysicalClass module(9). This object must contain the same value as the entPhysicalIndex of the physical entity from entPhysicalTable in ENTITY-MIB. ")
_CiuUpgradeOpStatusSrcImageLoc_Type = SnmpAdminString
_CiuUpgradeOpStatusSrcImageLoc_Object = MibTableColumn
ciuUpgradeOpStatusSrcImageLoc = _CiuUpgradeOpStatusSrcImageLoc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 9, 1, 4),
    _CiuUpgradeOpStatusSrcImageLoc_Type()
)
ciuUpgradeOpStatusSrcImageLoc.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciuUpgradeOpStatusSrcImageLoc.setStatus("current")
if mibBuilder.loadTexts:
    ciuUpgradeOpStatusSrcImageLoc.setDescription("An ASCII string specifying the source image location. For example the string could be 'bootflash:file1'. This object is only valid if the value of ciuUpgradeOpStatusOperation is 'copy'.")
_CiuUpgradeOpStatusDestImageLoc_Type = SnmpAdminString
_CiuUpgradeOpStatusDestImageLoc_Object = MibTableColumn
ciuUpgradeOpStatusDestImageLoc = _CiuUpgradeOpStatusDestImageLoc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 9, 1, 5),
    _CiuUpgradeOpStatusDestImageLoc_Type()
)
ciuUpgradeOpStatusDestImageLoc.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciuUpgradeOpStatusDestImageLoc.setStatus("current")
if mibBuilder.loadTexts:
    ciuUpgradeOpStatusDestImageLoc.setDescription("An ASCII string specifying the destination image location. For example the string could be 'bootflash:file1'.")


class _CiuUpgradeOpStatusJobStatus_Type(Integer32):
    """Custom type ciuUpgradeOpStatusJobStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("other", 2),
          ("failed", 3),
          ("inProgress", 4),
          ("success", 5),
          ("planned", 6))
    )


_CiuUpgradeOpStatusJobStatus_Type.__name__ = "Integer32"
_CiuUpgradeOpStatusJobStatus_Object = MibTableColumn
ciuUpgradeOpStatusJobStatus = _CiuUpgradeOpStatusJobStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 9, 1, 6),
    _CiuUpgradeOpStatusJobStatus_Type()
)
ciuUpgradeOpStatusJobStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciuUpgradeOpStatusJobStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciuUpgradeOpStatusJobStatus.setDescription("The status of this operation. 'unknown' - operation status unknown. 'other' - operation status other than defined here. 'failed' - this operation has failed 'inProgress' - this operation is active 'success' - this operation has completed successfully. 'planned' - this operation would be executed at later point of time.")
_CiuUpgradeOpStatusPercentCompl_Type = Integer32
_CiuUpgradeOpStatusPercentCompl_Object = MibTableColumn
ciuUpgradeOpStatusPercentCompl = _CiuUpgradeOpStatusPercentCompl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 9, 1, 7),
    _CiuUpgradeOpStatusPercentCompl_Type()
)
ciuUpgradeOpStatusPercentCompl.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciuUpgradeOpStatusPercentCompl.setStatus("current")
if mibBuilder.loadTexts:
    ciuUpgradeOpStatusPercentCompl.setDescription("The percentage completion of the upgrade operation selected from ciuUpgradeOpTable. If this object is invalid for a particular operation, identified by ciuUpgradeOpStatusOperation, then the value of this object would be -1. ")
_CiuUpgradeOpStatusJobStatusReas_Type = SnmpAdminString
_CiuUpgradeOpStatusJobStatusReas_Object = MibTableColumn
ciuUpgradeOpStatusJobStatusReas = _CiuUpgradeOpStatusJobStatusReas_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 9, 1, 8),
    _CiuUpgradeOpStatusJobStatusReas_Type()
)
ciuUpgradeOpStatusJobStatusReas.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciuUpgradeOpStatusJobStatusReas.setStatus("current")
if mibBuilder.loadTexts:
    ciuUpgradeOpStatusJobStatusReas.setDescription("Specifies the description of the cause of 'failed' state of the object 'ciuUpgradeOpStatusJobStatus'. This object would be a null string if value of 'ciuUpgradeOpStatusJobStatus' is anything other than 'failed'.")
_CiscoImageUpgradeMisc_ObjectIdentity = ObjectIdentity
ciscoImageUpgradeMisc = _CiscoImageUpgradeMisc_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 10)
)


class _CiuUpgradeMiscAutoCopy_Type(TruthValue):
    """Custom type ciuUpgradeMiscAutoCopy based on TruthValue"""
    defaultValue = 2


_CiuUpgradeMiscAutoCopy_Type.__name__ = "TruthValue"
_CiuUpgradeMiscAutoCopy_Object = MibScalar
ciuUpgradeMiscAutoCopy = _CiuUpgradeMiscAutoCopy_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 10, 1),
    _CiuUpgradeMiscAutoCopy_Type()
)
ciuUpgradeMiscAutoCopy.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciuUpgradeMiscAutoCopy.setStatus("current")
if mibBuilder.loadTexts:
    ciuUpgradeMiscAutoCopy.setDescription("Specifies whether or not the images on the active supervisor will be copied to the standby supervisor, if the standby supervisor exists. If the standby supervisor does not exist, the setting of this object to 'true' will not have any effect and no image copy will be done. ciuImageURITable lists all the images for the supervisor cards as well as the line cards. If this object is set to 'true', all the images pointed to by the instances of ciuImageURI will be automatically copied to the standby supervisor. For example, assume that the ciuImageURITable looks like below - entPhysicalIndex ciuImageVariableName ciuImageURI 25 'system' bootflash://image.bin 25 'kickstart' slot0://boot.bin 26 'ilce' bootflash://linecard.bin So, if the ciuUpgradeMiscAutoCopy is 'true', then bootflash://image.bin from the active supervisor will be copied to the bootflash://image.bin on the standby supervisor; slot0://boot.bin will be copied to the slot0://boot.bin on the standby supervisor etc. If this object is set to 'false' then this copying of the images will not be done.")
_CiuUpgradeMiscInfoTable_Object = MibTable
ciuUpgradeMiscInfoTable = _CiuUpgradeMiscInfoTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 11)
)
if mibBuilder.loadTexts:
    ciuUpgradeMiscInfoTable.setStatus("current")
if mibBuilder.loadTexts:
    ciuUpgradeMiscInfoTable.setDescription("A table showing additional information such as warnings during upgrade. The table would be emptied out once the value of ciuUpgradeOpCommand object is 'none'. ")
_CiuUpgradeMiscInfoEntry_Object = MibTableRow
ciuUpgradeMiscInfoEntry = _CiuUpgradeMiscInfoEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 11, 1)
)
ciuUpgradeMiscInfoEntry.setIndexNames(
    (0, "CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeMiscInfoIndex"),
)
if mibBuilder.loadTexts:
    ciuUpgradeMiscInfoEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciuUpgradeMiscInfoEntry.setDescription("An entry containing additional information of upgrade operation being performed on modules. Each entry is uniquely identified by ciuUpgradeMiscInfoIndex. If the info given in object ciuUpgradeMiscInfoDescr is not for any module then the value of ciuUpgradeMiscInfoModule would be 0.")
_CiuUpgradeMiscInfoIndex_Type = Unsigned32
_CiuUpgradeMiscInfoIndex_Object = MibTableColumn
ciuUpgradeMiscInfoIndex = _CiuUpgradeMiscInfoIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 11, 1, 1),
    _CiuUpgradeMiscInfoIndex_Type()
)
ciuUpgradeMiscInfoIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciuUpgradeMiscInfoIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciuUpgradeMiscInfoIndex.setDescription("This is an arbitrary integer which identifies uniquely an entry in this table. ")
_CiuUpgradeMiscInfoModule_Type = EntPhysicalIndexOrZero
_CiuUpgradeMiscInfoModule_Object = MibTableColumn
ciuUpgradeMiscInfoModule = _CiuUpgradeMiscInfoModule_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 11, 1, 2),
    _CiuUpgradeMiscInfoModule_Type()
)
ciuUpgradeMiscInfoModule.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciuUpgradeMiscInfoModule.setStatus("current")
if mibBuilder.loadTexts:
    ciuUpgradeMiscInfoModule.setDescription("The entPhysicalIndex of the module. The value of this object would be 0 if the information shown in ciuUpgradeMiscInfoDescr is not for any module.")
_CiuUpgradeMiscInfoDescr_Type = SnmpAdminString
_CiuUpgradeMiscInfoDescr_Object = MibTableColumn
ciuUpgradeMiscInfoDescr = _CiuUpgradeMiscInfoDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 1, 1, 11, 1, 3),
    _CiuUpgradeMiscInfoDescr_Type()
)
ciuUpgradeMiscInfoDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciuUpgradeMiscInfoDescr.setStatus("current")
if mibBuilder.loadTexts:
    ciuUpgradeMiscInfoDescr.setDescription("Specifies the miscelleneous information of the upgrade operation.")
_CiscoImageUpgradeMIBConform_ObjectIdentity = ObjectIdentity
ciscoImageUpgradeMIBConform = _CiscoImageUpgradeMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 2)
)
_CiuImageUpgradeCompliances_ObjectIdentity = ObjectIdentity
ciuImageUpgradeCompliances = _CiuImageUpgradeCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 2, 1)
)
_CiuImageUpgradeGroups_ObjectIdentity = ObjectIdentity
ciuImageUpgradeGroups = _CiuImageUpgradeGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 2, 2)
)

# Managed Objects groups

ciuImageUpgradeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 2, 2, 1)
)
ciuImageUpgradeGroup.setObjects(
    ("CISCO-IMAGE-UPGRADE-MIB", "ciuTotalImageVariables")
)
if mibBuilder.loadTexts:
    ciuImageUpgradeGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciuImageUpgradeGroup.setDescription("A collection of objects providing information about Image upgrade. ")

ciuImageVariableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 2, 2, 2)
)
ciuImageVariableGroup.setObjects(
    ("CISCO-IMAGE-UPGRADE-MIB", "ciuImageVariableName")
)
if mibBuilder.loadTexts:
    ciuImageVariableGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciuImageVariableGroup.setDescription("A group containing an object providing information about the type of the system images.")

ciuImageURIGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 2, 2, 3)
)
ciuImageURIGroup.setObjects(
    ("CISCO-IMAGE-UPGRADE-MIB", "ciuImageURI")
)
if mibBuilder.loadTexts:
    ciuImageURIGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciuImageURIGroup.setDescription("A group containing an object providing information about the name of system variable or parameter.")

ciuUpgradeOpGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 2, 2, 4)
)
ciuUpgradeOpGroup.setObjects(
      *(("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeOpCommand"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeOpStatus"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeOpNotifyOnCompletion"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeOpTimeStarted"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeOpTimeCompleted"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeOpAbort"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeOpStatusReason"))
)
if mibBuilder.loadTexts:
    ciuUpgradeOpGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciuUpgradeOpGroup.setDescription("A collection of objects for Upgrade operation.")

ciuUpgradeTargetGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 2, 2, 5)
)
ciuUpgradeTargetGroup.setObjects(
      *(("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeTargetAction"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeTargetEntryStatus"))
)
if mibBuilder.loadTexts:
    ciuUpgradeTargetGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciuUpgradeTargetGroup.setDescription("A collection of objects giving the modules and the type of image to be upgraded.")

ciuImageLocInputGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 2, 2, 6)
)
ciuImageLocInputGroup.setObjects(
      *(("CISCO-IMAGE-UPGRADE-MIB", "ciuImageLocInputURI"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuImageLocInputEntryStatus"))
)
if mibBuilder.loadTexts:
    ciuImageLocInputGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciuImageLocInputGroup.setDescription("A collection of objects giving the location of the images to be upgraded.")

ciuVersionCompChkGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 2, 2, 7)
)
ciuVersionCompChkGroup.setObjects(
      *(("CISCO-IMAGE-UPGRADE-MIB", "ciuVersionCompImageSame"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuVersionCompUpgradable"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuVersionCompUpgradeAction"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuVersionCompUpgradeBios"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuVersionCompUpgradeBootrom"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuVersionCompUpgradeLoader"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuVersionCompUpgradeImpact"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuVersionCompUpgradeReason"))
)
if mibBuilder.loadTexts:
    ciuVersionCompChkGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciuVersionCompChkGroup.setDescription("A collection of objects showing the results of the version compatibility check done.")

ciuUpgradeImageVersionGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 2, 2, 8)
)
ciuUpgradeImageVersionGroup.setObjects(
      *(("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeImageVersionVarName"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeImageVersionRunning"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeImageVersionNew"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeImageVersionUpgReqd"))
)
if mibBuilder.loadTexts:
    ciuUpgradeImageVersionGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciuUpgradeImageVersionGroup.setDescription("A collection of objects showing the current running images and the images to be upgraded with.")

ciuUpgradeOpStatusGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 2, 2, 9)
)
ciuUpgradeOpStatusGroup.setObjects(
      *(("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeOpStatusOperation"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeOpStatusModule"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeOpStatusSrcImageLoc"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeOpStatusDestImageLoc"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeOpStatusJobStatus"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeOpStatusPercentCompl"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeOpStatusJobStatusReas"))
)
if mibBuilder.loadTexts:
    ciuUpgradeOpStatusGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciuUpgradeOpStatusGroup.setDescription("A collection of objects showing the status of the upgrade operation.")

ciuUpgradeMiscGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 2, 2, 11)
)
ciuUpgradeMiscGroup.setObjects(
    ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeMiscAutoCopy")
)
if mibBuilder.loadTexts:
    ciuUpgradeMiscGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciuUpgradeMiscGroup.setDescription("A collection of objects for Miscelleneous operation.")

ciuUpgradeMiscInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 2, 2, 12)
)
ciuUpgradeMiscInfoGroup.setObjects(
      *(("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeMiscInfoModule"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeMiscInfoDescr"))
)
if mibBuilder.loadTexts:
    ciuUpgradeMiscInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciuUpgradeMiscInfoGroup.setDescription("A collection of objects for Miscelleneous info for upgrade operation.")

ciuUpgradeOpNewGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 2, 2, 14)
)
ciuUpgradeOpNewGroup.setObjects(
      *(("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeJobStatusNotifyOnCompletion"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeOpLastCommand"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeOpLastStatus"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeOpLastStatusReason"))
)
if mibBuilder.loadTexts:
    ciuUpgradeOpNewGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciuUpgradeOpNewGroup.setDescription("A collection of objects for Upgrade operation.")


# Notification objects

ciuUpgradeOpCompletionNotify = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 0, 1)
)
ciuUpgradeOpCompletionNotify.setObjects(
      *(("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeOpCommand"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeOpStatus"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeOpTimeCompleted"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeOpLastCommand"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeOpLastStatus"))
)
if mibBuilder.loadTexts:
    ciuUpgradeOpCompletionNotify.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciuUpgradeOpCompletionNotify.setDescription("A ciuUpgradeOpCompletionNotify is sent at the completion of upgrade operation denoted by ciuUpgradeOpCommand object if such a notification was requested when the operation was initiated. ciuUpgradeOpCommand indicates the type of operation. ciuUpgradeOpStatus indicates the result of the operation. ciuUpgradeOpTimeCompleted indicates the time when the operation is completed. ciuUpgradeopLastCommand indicates the previous operation that was executed. ciuUpgradeOpLastStatus indicates the result of previous operation.")

ciuUpgradeJobStatusNotify = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 0, 2)
)
ciuUpgradeJobStatusNotify.setObjects(
      *(("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeOpStatusOperation"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeOpStatusModule"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeOpStatusSrcImageLoc"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeOpStatusDestImageLoc"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeOpStatusJobStatus"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeOpStatusPercentCompl"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeOpStatusJobStatusReas"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeOpStatus"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeOpStatusReason"))
)
if mibBuilder.loadTexts:
    ciuUpgradeJobStatusNotify.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciuUpgradeJobStatusNotify.setDescription("A ciuUpgradeJobStatusNotify is sent when there is status change in the upgrade process. ciuUpgradeOpStatusOperation indicates the operation to change the upgrade status. ciuUpgradeOpStatusModule indicates which module is affected. ciuUpgradeOpStatusSrcImageLoc indicates location of source image if applicable. ciuUpgradeOpStatusDestImageLoc indicates location of destination image if applicable. ciuUpgradeOpStatusJobStatus indicates the result of this operation to change the status. ciuUpgradeOpStatusPercentCompl indicates percentage of the operation that has been completed. ciuUpgradeOpStatusJobStatusReas gives explanation of the faiure if there is a failure. ciuUpgradeOpStatus indicates the result of the operation at higher level. ciuUpgradeOpStatusReason gives detailed explanation if ciuUpgradeOpStatus is not successful.")


# Notifications groups

ciuUpgradeNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 2, 2, 10)
)
ciuUpgradeNotificationGroup.setObjects(
    ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeOpCompletionNotify")
)
if mibBuilder.loadTexts:
    ciuUpgradeNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciuUpgradeNotificationGroup.setDescription("A collection of notifications for upgrade operations. ")

ciuUpgradeNotificationGroupSup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 2, 2, 13)
)
ciuUpgradeNotificationGroupSup.setObjects(
    ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeJobStatusNotify")
)
if mibBuilder.loadTexts:
    ciuUpgradeNotificationGroupSup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciuUpgradeNotificationGroupSup.setDescription("A collection of notifications for upgrade operations. ")


# Agent capabilities


# Module compliance

ciuImageUpgradeCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 2, 1, 1)
)
ciuImageUpgradeCompliance.setObjects(
      *(("CISCO-IMAGE-UPGRADE-MIB", "ciuImageUpgradeGroup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuImageVariableGroup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuImageURIGroup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeOpGroup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuImageLocInputGroup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuVersionCompChkGroup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeImageVersionGroup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeOpStatusGroup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeNotificationGroup"))
)
if mibBuilder.loadTexts:
    ciuImageUpgradeCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciuImageUpgradeCompliance.setDescription("Compliance statement for Image Upgrade MIB. For the (mandatory) ciuImageLocInputGroup, it is compliant to allow only a limited number of entries to be created and concurrently 'active' in the ciuImageLocInputTable table. ")

ciuImageUpgradeComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 2, 1, 2)
)
ciuImageUpgradeComplianceRev1.setObjects(
      *(("CISCO-IMAGE-UPGRADE-MIB", "ciuImageUpgradeGroup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuImageVariableGroup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuImageURIGroup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeOpGroup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuImageLocInputGroup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuVersionCompChkGroup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeImageVersionGroup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeOpStatusGroup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeNotificationGroup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeMiscGroup"))
)
if mibBuilder.loadTexts:
    ciuImageUpgradeComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciuImageUpgradeComplianceRev1.setDescription("Compliance statement for Image Upgrade MIB. For the (mandatory) ciuImageLocInputGroup, it is compliant to allow only a limited number of entries to be created and concurrently 'active' in the ciuImageLocInputTable table. ")

ciuImageUpgradeComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 2, 1, 3)
)
ciuImageUpgradeComplianceRev2.setObjects(
      *(("CISCO-IMAGE-UPGRADE-MIB", "ciuImageUpgradeGroup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuImageVariableGroup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuImageURIGroup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeOpGroup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuImageLocInputGroup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuVersionCompChkGroup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeImageVersionGroup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeOpStatusGroup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeNotificationGroup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeMiscGroup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeMiscInfoGroup"))
)
if mibBuilder.loadTexts:
    ciuImageUpgradeComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciuImageUpgradeComplianceRev2.setDescription("Compliance statement for Image Upgrade MIB. For the (mandatory) ciuImageLocInputGroup, it is compliant to allow only a limited number of entries to be created and concurrently 'active' in the ciuImageLocInputTable table.")

ciuImageUpgradeComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 2, 1, 4)
)
ciuImageUpgradeComplianceRev3.setObjects(
      *(("CISCO-IMAGE-UPGRADE-MIB", "ciuImageUpgradeGroup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuImageVariableGroup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuImageURIGroup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeOpGroup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuImageLocInputGroup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuVersionCompChkGroup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeImageVersionGroup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeOpStatusGroup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeNotificationGroup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeNotificationGroupSup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeMiscGroup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeMiscInfoGroup"))
)
if mibBuilder.loadTexts:
    ciuImageUpgradeComplianceRev3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciuImageUpgradeComplianceRev3.setDescription("Compliance statement for Image Upgrade MIB. For the (mandatory) ciuImageLocInputGroup, it is compliant to allow only a limited number of entries to be created and concurrently 'active' in the ciuImageLocInputTable table.")

ciuImageUpgradeComplianceRev4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 360, 2, 1, 5)
)
ciuImageUpgradeComplianceRev4.setObjects(
      *(("CISCO-IMAGE-UPGRADE-MIB", "ciuImageUpgradeGroup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuImageVariableGroup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuImageURIGroup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeOpGroup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuImageLocInputGroup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuVersionCompChkGroup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeImageVersionGroup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeOpStatusGroup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeNotificationGroup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeNotificationGroupSup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeMiscGroup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeMiscInfoGroup"),
        ("CISCO-IMAGE-UPGRADE-MIB", "ciuUpgradeOpNewGroup"))
)
if mibBuilder.loadTexts:
    ciuImageUpgradeComplianceRev4.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciuImageUpgradeComplianceRev4.setDescription("Compliance statement for Image Upgrade MIB. For the (mandatory) ciuImageLocInputGroup, it is compliant to allow only a limited number of entries to be created and concurrently 'active' in the ciuImageLocInputTable table.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IMAGE-UPGRADE-MIB",
    **{"CiuImageVariableTypeName": CiuImageVariableTypeName,
       "ciscoImageUpgradeMIB": ciscoImageUpgradeMIB,
       "ciscoImageUpgradeMIBNotifs": ciscoImageUpgradeMIBNotifs,
       "ciuUpgradeOpCompletionNotify": ciuUpgradeOpCompletionNotify,
       "ciuUpgradeJobStatusNotify": ciuUpgradeJobStatusNotify,
       "ciscoImageUpgradeMIBObjects": ciscoImageUpgradeMIBObjects,
       "ciscoImageUpgradeConfig": ciscoImageUpgradeConfig,
       "ciuTotalImageVariables": ciuTotalImageVariables,
       "ciuImageVariableTable": ciuImageVariableTable,
       "ciuImageVariableEntry": ciuImageVariableEntry,
       "ciuImageVariableName": ciuImageVariableName,
       "ciuImageURITable": ciuImageURITable,
       "ciuImageURIEntry": ciuImageURIEntry,
       "ciuImageURI": ciuImageURI,
       "ciscoImageUpgradeOp": ciscoImageUpgradeOp,
       "ciuUpgradeOpCommand": ciuUpgradeOpCommand,
       "ciuUpgradeOpStatus": ciuUpgradeOpStatus,
       "ciuUpgradeOpNotifyOnCompletion": ciuUpgradeOpNotifyOnCompletion,
       "ciuUpgradeOpTimeStarted": ciuUpgradeOpTimeStarted,
       "ciuUpgradeOpTimeCompleted": ciuUpgradeOpTimeCompleted,
       "ciuUpgradeOpAbort": ciuUpgradeOpAbort,
       "ciuUpgradeOpStatusReason": ciuUpgradeOpStatusReason,
       "ciuUpgradeOpLastCommand": ciuUpgradeOpLastCommand,
       "ciuUpgradeOpLastStatus": ciuUpgradeOpLastStatus,
       "ciuUpgradeOpLastStatusReason": ciuUpgradeOpLastStatusReason,
       "ciuUpgradeJobStatusNotifyOnCompletion": ciuUpgradeJobStatusNotifyOnCompletion,
       "ciuUpgradeTargetTable": ciuUpgradeTargetTable,
       "ciuUpgradeTargetEntry": ciuUpgradeTargetEntry,
       "ciuUpgradeTargetAction": ciuUpgradeTargetAction,
       "ciuUpgradeTargetEntryStatus": ciuUpgradeTargetEntryStatus,
       "ciuImageLocInputTable": ciuImageLocInputTable,
       "ciuImageLocInputEntry": ciuImageLocInputEntry,
       "ciuImageLocInputURI": ciuImageLocInputURI,
       "ciuImageLocInputEntryStatus": ciuImageLocInputEntryStatus,
       "ciuVersionCompChkTable": ciuVersionCompChkTable,
       "ciuVersionCompChkEntry": ciuVersionCompChkEntry,
       "ciuVersionCompImageSame": ciuVersionCompImageSame,
       "ciuVersionCompUpgradable": ciuVersionCompUpgradable,
       "ciuVersionCompUpgradeAction": ciuVersionCompUpgradeAction,
       "ciuVersionCompUpgradeBios": ciuVersionCompUpgradeBios,
       "ciuVersionCompUpgradeBootrom": ciuVersionCompUpgradeBootrom,
       "ciuVersionCompUpgradeLoader": ciuVersionCompUpgradeLoader,
       "ciuVersionCompUpgradeImpact": ciuVersionCompUpgradeImpact,
       "ciuVersionCompUpgradeReason": ciuVersionCompUpgradeReason,
       "ciuUpgradeImageVersionTable": ciuUpgradeImageVersionTable,
       "ciuUpgradeImageVersionEntry": ciuUpgradeImageVersionEntry,
       "ciuUpgradeImageVersionIndex": ciuUpgradeImageVersionIndex,
       "ciuUpgradeImageVersionVarName": ciuUpgradeImageVersionVarName,
       "ciuUpgradeImageVersionRunning": ciuUpgradeImageVersionRunning,
       "ciuUpgradeImageVersionNew": ciuUpgradeImageVersionNew,
       "ciuUpgradeImageVersionUpgReqd": ciuUpgradeImageVersionUpgReqd,
       "ciuUpgradeOpStatusTable": ciuUpgradeOpStatusTable,
       "ciuUpgradeOpStatusEntry": ciuUpgradeOpStatusEntry,
       "ciuUpgradeOpStatusOperIndex": ciuUpgradeOpStatusOperIndex,
       "ciuUpgradeOpStatusOperation": ciuUpgradeOpStatusOperation,
       "ciuUpgradeOpStatusModule": ciuUpgradeOpStatusModule,
       "ciuUpgradeOpStatusSrcImageLoc": ciuUpgradeOpStatusSrcImageLoc,
       "ciuUpgradeOpStatusDestImageLoc": ciuUpgradeOpStatusDestImageLoc,
       "ciuUpgradeOpStatusJobStatus": ciuUpgradeOpStatusJobStatus,
       "ciuUpgradeOpStatusPercentCompl": ciuUpgradeOpStatusPercentCompl,
       "ciuUpgradeOpStatusJobStatusReas": ciuUpgradeOpStatusJobStatusReas,
       "ciscoImageUpgradeMisc": ciscoImageUpgradeMisc,
       "ciuUpgradeMiscAutoCopy": ciuUpgradeMiscAutoCopy,
       "ciuUpgradeMiscInfoTable": ciuUpgradeMiscInfoTable,
       "ciuUpgradeMiscInfoEntry": ciuUpgradeMiscInfoEntry,
       "ciuUpgradeMiscInfoIndex": ciuUpgradeMiscInfoIndex,
       "ciuUpgradeMiscInfoModule": ciuUpgradeMiscInfoModule,
       "ciuUpgradeMiscInfoDescr": ciuUpgradeMiscInfoDescr,
       "ciscoImageUpgradeMIBConform": ciscoImageUpgradeMIBConform,
       "ciuImageUpgradeCompliances": ciuImageUpgradeCompliances,
       "ciuImageUpgradeCompliance": ciuImageUpgradeCompliance,
       "ciuImageUpgradeComplianceRev1": ciuImageUpgradeComplianceRev1,
       "ciuImageUpgradeComplianceRev2": ciuImageUpgradeComplianceRev2,
       "ciuImageUpgradeComplianceRev3": ciuImageUpgradeComplianceRev3,
       "ciuImageUpgradeComplianceRev4": ciuImageUpgradeComplianceRev4,
       "ciuImageUpgradeGroups": ciuImageUpgradeGroups,
       "ciuImageUpgradeGroup": ciuImageUpgradeGroup,
       "ciuImageVariableGroup": ciuImageVariableGroup,
       "ciuImageURIGroup": ciuImageURIGroup,
       "ciuUpgradeOpGroup": ciuUpgradeOpGroup,
       "ciuUpgradeTargetGroup": ciuUpgradeTargetGroup,
       "ciuImageLocInputGroup": ciuImageLocInputGroup,
       "ciuVersionCompChkGroup": ciuVersionCompChkGroup,
       "ciuUpgradeImageVersionGroup": ciuUpgradeImageVersionGroup,
       "ciuUpgradeOpStatusGroup": ciuUpgradeOpStatusGroup,
       "ciuUpgradeNotificationGroup": ciuUpgradeNotificationGroup,
       "ciuUpgradeMiscGroup": ciuUpgradeMiscGroup,
       "ciuUpgradeMiscInfoGroup": ciuUpgradeMiscInfoGroup,
       "ciuUpgradeNotificationGroupSup": ciuUpgradeNotificationGroupSup,
       "ciuUpgradeOpNewGroup": ciuUpgradeOpNewGroup}
)
