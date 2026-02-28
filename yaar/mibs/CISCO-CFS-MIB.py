# SNMP MIB module (CISCO-CFS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CFS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:09:50 2026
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

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType")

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
 TextualConvention,
 TimeStamp) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp")


# MODULE-IDENTITY

ciscoCFSMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 433)
)
if mibBuilder.loadTexts:
    ciscoCFSMIB.setRevisions(
        ("2006-06-13 00:00",
         "2005-11-30 00:00",
         "2005-04-27 00:00",
         "2004-12-24 00:00",
         "2004-12-03 00:00",
         "2004-09-15 00:00")
    )
if mibBuilder.loadTexts:
    ciscoCFSMIB.setLastUpdated("200606130000Z")
if mibBuilder.loadTexts:
    ciscoCFSMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoCFSMIB.setContactInfo(" Cisco Systems Network Management Technology Group Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-san@cisco.com")
if mibBuilder.loadTexts:
    ciscoCFSMIB.setDescription("This MIB applies to one or more of a set of devices which have connectivity through some kind of 'fabric'. Many features which run in such an environment require the exchange of information between the peer devices which participate in providing the feature. An example of the type of information exchanged is configuration information. It would be advantageous to have the ability to have configuration for a feature done on one device and propagated to all other devices in the fabric. Cisco Fabric Service (CFS) is a general mechanism for data distribution within the fabric that could be used by most features. A feature supported in a device may or may not be CFS capable. In case a feature is CFS capable, the control of the CFS operations are instrumented through this MIB. A CFS capable feature can be enabled for data distribution within the fabric by the user via SNMP. When a CFS capable feature is enabled for data distribution, CFS operations can then be performed for that particular feature. As part of the CFS configuration the first mandatory step is to explicitly enable the feature for data distribution. This enabling of distribution for a feature needs to be done for those devices in the fabric where the distribution is intended. Following this mandatory step, feature specific configurations can be instrumented in the respective MIBs. Once a feature is enabled for data distribution, first subsequent feature specific configuration SET operation results in a snapshot of current 'Running Configuration' of the feature, on the local device. This snapshot is used for subsequent modifications by feature specific SET operations. Such modified configuration is referred to as 'Pending Configuration'. There can only be one 'Pending Configuration' in the fabric. Additionally, such 'Pending Configuration' can be maintained within the context of additional scope, specific to the respective features. The user who initiates the creation of the 'Pending Configuration' is its owner. When a 'Pending Configuration' for a feature exists in one of the devices of the fabric, an attempt to create a 'Pending Configuration' for the same feature and on a different device by way of feature specific SET operation results in an error. This means feature specific SET operations intended for distribution can only be performed on the device that has the 'Pending Configuration' with it. This ensures data consistency for distribution. Once the configuration of a feature is ready to be distributed to all devices connected to the fabric, a 'commit' action performed on the local device overwrites the local 'Running Configuration' and then distributes the new local 'Running Configuration' to all other devices in the fabric. The successful 'commit' action also results into destroying of the 'Pending Configuration' and makes the feature available for new distribution. Any attempt to perform 'commit' without any modification results in to an error. The 'commit' action can only be performed by the owner of the 'Pending Configuration'. The 'Pending Configuration' can optionally be destroyed without any distribution. This can be done by using either 'abort' or 'clear' action. The 'abort' action needs to performed only on that device where the 'Pending Configuration' exists and can only be performed by the owner of the 'Pending Configuration'. The 'clear' action can be initiated through any of the devices in the fabric. The successful 'abort' or 'clear' operation makes the feature available for new distribution. The CFS, in addition to providing the basic distribution infrastructure to the CFS capable features in a stable fabric, also provides infrastructure to handle data distribution when two stable fabrics merge. This MIB module is to facilitate the global level control (enabling/disabling) and actions (commit/abort/clear) over the CFS capable features in the system. Glossary of the terms used in this MIB: -------------------------------------- VSAN - Virtual Storage Area Network, similar to a VLAN. CFS feature Scope - The scope of distribution. The scope provides the context within which the CFS actions are performed on a CFS capable feature. CFS Fabric Merge - The merging of two stable fabrics. The CFS provides infrastructure to handle data distribution for CFS distribution enabled features when the two stable fabrics merge. CFS control and actions : CFS Distribution Enable - This is to enable data distribution for CFS capable feature. CFS Distribution Disable - This is to disable data distribution for CFS capable feature. CFS Commit - This is to commit the 'Pending Configuration' on the local device. This action triggers the distribution of the 'Pending Configuration' to all the devices in the fabric. CFS Abort - This is to Destroy the 'Pending Configuration' on the local device without any distribution. Once local 'Pending Configuration' is destroyed, creation of 'Pending Configuration' in the local or any other device connected to the fabric is allowed. CFS Clear - This is to Destroy the 'Pending Configuration' that exists in any of the device in the fabric. Once 'Pending Configuration' that exists with one of the devices in the fabric is destroyed, creation of 'Pending Configuration' in the local or any other device connected to the fabric is allowed. ")


# Types definitions


# TEXTUAL-CONVENTIONS



class CiscoCFSAction(TextualConvention, Integer32):
    status = "current"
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
        *(("noop", 1),
          ("enable", 2),
          ("disable", 3),
          ("commit", 4),
          ("abort", 5),
          ("clear", 6))
    )

    if mibBuilder.loadTexts:
        description = "Actions available for the CFS. 'noop' - No operation 'enable' - CFS Distribution Enable 'disable' - CFS Distribution Disable 'commit' - CFS Commit 'abort' - CFS Abort 'clear' - CFS Clear. This can be initiated by any user who has write access to the object of 'CiscoCFSAction' type. "


class CiscoCFSFeatureStatus(TextualConvention, Integer32):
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
        *(("unknown", 1),
          ("enabled", 2),
          ("disabled", 3))
    )

    if mibBuilder.loadTexts:
        description = "Status of the CFS capable feature. 'unknown' - Unknown status 'enabled' - Feature is enabled for CFS operations 'disabled' - Feature is disabled for any CFS operations "


class CiscoCFSFeatureActionResult(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("success", 2),
          ("failed", 3),
          ("inProgress", 4),
          ("partialSuccess", 5))
    )

    if mibBuilder.loadTexts:
        description = "Result of the action performed on a CFS capable feature. 'none' - No previous action was performed 'success' - Execution of the action triggered is completed Successfully 'failed' - Execution of the action has failed 'inProgress' - Execution of the action triggered is in progress 'partialSuccess' - Execution of the action triggered has succeeded partially in the fabric "


class CiscoCFSScopeType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("vsanID", 2))
    )

    if mibBuilder.loadTexts:
        description = "A generic value that represents the type of CFS feature scope. 'none' - No scope 'vsanID' - VSAN scope "


class CiscoCFSScopeValue(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "Denotes a CFS feature scope value to be used with CiscoCFSScopeType. A CiscoCFSScopeValue is always interpreted within the context of an CiscoCFSScopeType value. Every usage of the CiscoCFSScopeValue textual convention is required to specify the CiscoCFSScopeType object which provides the context. The encoding of the CiscoCFSScopeValue object for a specific scope type is as below: ScopeType Octets Contents Encoding --------- ------ -------- -------- vsanID 1-4 VSAN ID of the VSAN network-byte order "


# MIB Managed Objects in the order of their OIDs

_CiscoCFSMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoCFSMIBNotifs = _CiscoCFSMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 0)
)
_CiscoCFSMIBObjects_ObjectIdentity = ObjectIdentity
ciscoCFSMIBObjects = _CiscoCFSMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1)
)
_CfsFeature_ObjectIdentity = ObjectIdentity
cfsFeature = _CfsFeature_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1)
)
_CfsFeatureOpTable_Object = MibTable
cfsFeatureOpTable = _CfsFeatureOpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cfsFeatureOpTable.setStatus("current")
if mibBuilder.loadTexts:
    cfsFeatureOpTable.setDescription("This table lists all the CFS capable features in the local device. The table provides control, actions, current operating state information and last action result information for CFS capable features. Each entry in this table represents a CFS capable feature. An entry in the table is created by the agent when CFS capable feature registers with CFS infrastructure. The agent removes the entry from the table when the CFS capable de-registers with CFS infrastructure. Management application can not create new entry in this table. ")
_CfsFeatureOpEntry_Object = MibTableRow
cfsFeatureOpEntry = _CfsFeatureOpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 1, 1)
)
cfsFeatureOpEntry.setIndexNames(
    (0, "CISCO-CFS-MIB", "cfsFeatureOpName"),
)
if mibBuilder.loadTexts:
    cfsFeatureOpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfsFeatureOpEntry.setDescription("A conceptual row in the cfsFeatureOpTable. Each row represents a CFS capable feature in the system. ")


class _CfsFeatureOpName_Type(SnmpAdminString):
    """Custom type cfsFeatureOpName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CfsFeatureOpName_Type.__name__ = "SnmpAdminString"
_CfsFeatureOpName_Object = MibTableColumn
cfsFeatureOpName = _CfsFeatureOpName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 1, 1, 1),
    _CfsFeatureOpName_Type()
)
cfsFeatureOpName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfsFeatureOpName.setStatus("current")
if mibBuilder.loadTexts:
    cfsFeatureOpName.setDescription("A human readable string value uniquely identifying the name of this feature. ")
_CfsFeatureOpAction_Type = CiscoCFSAction
_CfsFeatureOpAction_Object = MibTableColumn
cfsFeatureOpAction = _CfsFeatureOpAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 1, 1, 2),
    _CfsFeatureOpAction_Type()
)
cfsFeatureOpAction.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cfsFeatureOpAction.setStatus("current")
if mibBuilder.loadTexts:
    cfsFeatureOpAction.setDescription("The CFS action to be triggered for the feature. An operator should successfully enable CFS distribution of a feature by issuing an 'enable' action before performing a 'commit' or 'abort' operation. The value of this object and the values of corresponding instance of cfsFeatureOpScopeType and cfsFeatureOpScopeVal are interpreted and applied together as single CFS action trigger on the feature. The scope type and values provide the context/scope within which the this action is applied. Setting of this object will fail with 'inconsistentValue', if the value of the corresponding instance of cfsFeatureOpLastActionResult is 'inProgress'. However, the value of this object can be set to 'clear' regardless of the value of the corresponding instance of cfsFeatureOpLastActionResult. Retrieving the value of this object via SNMP will always return 'noop'. ")


class _CfsFeatureOpScopeType_Type(CiscoCFSScopeType):
    """Custom type cfsFeatureOpScopeType based on CiscoCFSScopeType"""
    defaultValue = 1


_CfsFeatureOpScopeType_Type.__name__ = "CiscoCFSScopeType"
_CfsFeatureOpScopeType_Object = MibTableColumn
cfsFeatureOpScopeType = _CfsFeatureOpScopeType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 1, 1, 3),
    _CfsFeatureOpScopeType_Type()
)
cfsFeatureOpScopeType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cfsFeatureOpScopeType.setStatus("current")
if mibBuilder.loadTexts:
    cfsFeatureOpScopeType.setDescription("The value of this object specifies the type of the value of the corresponding instance of cfsFeatureOpScopeVal. The agent is not required to retain the modified value of this object across the agent restart. ")


class _CfsFeatureOpScopeVal_Type(CiscoCFSScopeValue):
    """Custom type cfsFeatureOpScopeVal based on CiscoCFSScopeValue"""
    defaultHexValue = ""

    subtypeSpec = CiscoCFSScopeValue.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CfsFeatureOpScopeVal_Type.__name__ = "CiscoCFSScopeValue"
_CfsFeatureOpScopeVal_Object = MibTableColumn
cfsFeatureOpScopeVal = _CfsFeatureOpScopeVal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 1, 1, 4),
    _CfsFeatureOpScopeVal_Type()
)
cfsFeatureOpScopeVal.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cfsFeatureOpScopeVal.setStatus("current")
if mibBuilder.loadTexts:
    cfsFeatureOpScopeVal.setDescription("The CFS feature scope value to be used with cfsFeatureOpScopeType. The value of this object may not be relevant when the value of the corresponding instance of cfsFeatureOpAction is SET to 'enable' or 'disable'. The agent is not required to retain the modified value of this object across the agent restart. ")
_CfsFeatureOpLastAction_Type = CiscoCFSAction
_CfsFeatureOpLastAction_Object = MibTableColumn
cfsFeatureOpLastAction = _CfsFeatureOpLastAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 1, 1, 5),
    _CfsFeatureOpLastAction_Type()
)
cfsFeatureOpLastAction.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfsFeatureOpLastAction.setStatus("current")
if mibBuilder.loadTexts:
    cfsFeatureOpLastAction.setDescription("The last action performed on this feature. If no action has been triggered for the feature since the last reboot of the system, then retrieving the value of this object will return 'noop'. ")
_CfsFeatureOpLastScopeType_Type = CiscoCFSScopeType
_CfsFeatureOpLastScopeType_Object = MibTableColumn
cfsFeatureOpLastScopeType = _CfsFeatureOpLastScopeType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 1, 1, 6),
    _CfsFeatureOpLastScopeType_Type()
)
cfsFeatureOpLastScopeType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfsFeatureOpLastScopeType.setStatus("current")
if mibBuilder.loadTexts:
    cfsFeatureOpLastScopeType.setDescription("The last CFS feature scope type used for cfsFeatureOpLastAction. If no action has been triggered for the feature since the last reboot of the system, then retrieving the value of this object will return 'none'. ")


class _CfsFeatureOpLastScopeVal_Type(CiscoCFSScopeValue):
    """Custom type cfsFeatureOpLastScopeVal based on CiscoCFSScopeValue"""
    subtypeSpec = CiscoCFSScopeValue.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CfsFeatureOpLastScopeVal_Type.__name__ = "CiscoCFSScopeValue"
_CfsFeatureOpLastScopeVal_Object = MibTableColumn
cfsFeatureOpLastScopeVal = _CfsFeatureOpLastScopeVal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 1, 1, 7),
    _CfsFeatureOpLastScopeVal_Type()
)
cfsFeatureOpLastScopeVal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfsFeatureOpLastScopeVal.setStatus("current")
if mibBuilder.loadTexts:
    cfsFeatureOpLastScopeVal.setDescription("The last CFS feature scope value used for cfsFeatureOpLastScopeType. If no action has been triggered for the feature since the last reboot of the system, then retrieving the value of this object will return zero-length string. ")
_CfsFeatureOpLastActionResult_Type = CiscoCFSFeatureActionResult
_CfsFeatureOpLastActionResult_Object = MibTableColumn
cfsFeatureOpLastActionResult = _CfsFeatureOpLastActionResult_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 1, 1, 8),
    _CfsFeatureOpLastActionResult_Type()
)
cfsFeatureOpLastActionResult.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfsFeatureOpLastActionResult.setStatus("current")
if mibBuilder.loadTexts:
    cfsFeatureOpLastActionResult.setDescription("The result of the execution of the last action (represented by the value of cfsFeatureOpLastAction) for the feature. When the value of this object is 'actionInProgress', the value of the corresponding instance of cfsFeatureOpAction can not be modified. ")
_CfsFeatureOpLastFailureReason_Type = SnmpAdminString
_CfsFeatureOpLastFailureReason_Object = MibTableColumn
cfsFeatureOpLastFailureReason = _CfsFeatureOpLastFailureReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 1, 1, 9),
    _CfsFeatureOpLastFailureReason_Type()
)
cfsFeatureOpLastFailureReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfsFeatureOpLastFailureReason.setStatus("current")
if mibBuilder.loadTexts:
    cfsFeatureOpLastFailureReason.setDescription("The failure reason description for the failed execution of last action performed on this feature. If the corresponding instance of cfsFeatureOpLastActionResult has the value 'actionFailed', then this object contains the reason as to why it failed. Otherwise, the value of this object is the zero-length string. ")


class _CfsFeatureOpShowCfgOption_Type(Integer32):
    """Custom type cfsFeatureOpShowCfgOption based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("runningConfig", 1),
          ("pendingConfig", 2))
    )


_CfsFeatureOpShowCfgOption_Type.__name__ = "Integer32"
_CfsFeatureOpShowCfgOption_Object = MibTableColumn
cfsFeatureOpShowCfgOption = _CfsFeatureOpShowCfgOption_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 1, 1, 10),
    _CfsFeatureOpShowCfgOption_Type()
)
cfsFeatureOpShowCfgOption.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cfsFeatureOpShowCfgOption.setStatus("deprecated")
if mibBuilder.loadTexts:
    cfsFeatureOpShowCfgOption.setDescription("This object provides a means for management applications to either view the contents of 'Running Configuration' or 'Pending Configuration'. When the value of this object is 'runningConfig', all the subsequent configuration retrieval for this feature will be from 'Running Configuration' on the local device. When the value of this object is 'pendingConfig', all the subsequent configuration retrieval for this feature will be from 'Pending Configuration' on the local device. The value of this object is meaningful only when the value of the corresponding instance of 'cfsFeatureOpStatus' is 'enabled'. The agent is not required to retain the modified value of this object across the agent restart. ")
_CfsFeatureOpStatus_Type = CiscoCFSFeatureStatus
_CfsFeatureOpStatus_Object = MibTableColumn
cfsFeatureOpStatus = _CfsFeatureOpStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 1, 1, 11),
    _CfsFeatureOpStatus_Type()
)
cfsFeatureOpStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfsFeatureOpStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfsFeatureOpStatus.setDescription("The current operating status of the feature. ")


class _CfsFeatureOpAttribs_Type(Bits):
    """Custom type cfsFeatureOpAttribs based on Bits"""
    namedValues = NamedValues(
        *(("fcFabric", 0),
          ("ipNetwork", 1),
          ("vsanScope", 2))
    )

_CfsFeatureOpAttribs_Type.__name__ = "Bits"
_CfsFeatureOpAttribs_Object = MibTableColumn
cfsFeatureOpAttribs = _CfsFeatureOpAttribs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 1, 1, 12),
    _CfsFeatureOpAttribs_Type()
)
cfsFeatureOpAttribs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfsFeatureOpAttribs.setStatus("current")
if mibBuilder.loadTexts:
    cfsFeatureOpAttribs.setDescription("The value of this object represents the attributes of a CFS capable feature as registered with the CFS infrastructure. 'fcFabric' - indicates that the CFS based distribution for a feature spans the entire FC (Fibre Channel) fabric 'ipNetwork' - indicates that the CFS based distribution for a feature spans the entire IP network 'vsanScope' - indicates that the CFS based distribution for a feature is done on per VSAN basis and restricted to a specific VSAN in a FC (Fibre Channel) fabric ")
_CfsPendingConfOwnerTable_Object = MibTable
cfsPendingConfOwnerTable = _CfsPendingConfOwnerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cfsPendingConfOwnerTable.setStatus("current")
if mibBuilder.loadTexts:
    cfsPendingConfOwnerTable.setDescription("This table contains per-feature 'Pending Configuration' owner information. This table will have entries only for those features for which 'Pending Configuration' exists in one of the devices in the fabric. This table provides the 'Pending Configuration' owner (type and name) information and Device address where the 'Pending Configuration' exists in the fabric. The 'Pending Configuration' owner details are per CFS capable feature within a specific scope. ")
_CfsPendingConfOwnerEntry_Object = MibTableRow
cfsPendingConfOwnerEntry = _CfsPendingConfOwnerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 2, 1)
)
cfsPendingConfOwnerEntry.setIndexNames(
    (0, "CISCO-CFS-MIB", "cfsFeatureOpName"),
    (0, "CISCO-CFS-MIB", "cfsPendingConfOwnerScopeType"),
    (0, "CISCO-CFS-MIB", "cfsPendingConfOwnerScopeVal"),
)
if mibBuilder.loadTexts:
    cfsPendingConfOwnerEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfsPendingConfOwnerEntry.setDescription("A conceptual row in the 'cfsPendingConfOwnerTable'. Each row represents a CFS capable feature within the context of the combination of scope type and scope value in the system. ")
_CfsPendingConfOwnerScopeType_Type = CiscoCFSScopeType
_CfsPendingConfOwnerScopeType_Object = MibTableColumn
cfsPendingConfOwnerScopeType = _CfsPendingConfOwnerScopeType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 2, 1, 1),
    _CfsPendingConfOwnerScopeType_Type()
)
cfsPendingConfOwnerScopeType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfsPendingConfOwnerScopeType.setStatus("current")
if mibBuilder.loadTexts:
    cfsPendingConfOwnerScopeType.setDescription("This indicates the type of the cfsPendingConfOwnerScopeVal. ")


class _CfsPendingConfOwnerScopeVal_Type(CiscoCFSScopeValue):
    """Custom type cfsPendingConfOwnerScopeVal based on CiscoCFSScopeValue"""
    subtypeSpec = CiscoCFSScopeValue.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CfsPendingConfOwnerScopeVal_Type.__name__ = "CiscoCFSScopeValue"
_CfsPendingConfOwnerScopeVal_Object = MibTableColumn
cfsPendingConfOwnerScopeVal = _CfsPendingConfOwnerScopeVal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 2, 1, 2),
    _CfsPendingConfOwnerScopeVal_Type()
)
cfsPendingConfOwnerScopeVal.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfsPendingConfOwnerScopeVal.setStatus("current")
if mibBuilder.loadTexts:
    cfsPendingConfOwnerScopeVal.setDescription("The CFS scope value used with cfsPendingConfOwnerScopeType. This indicates the scope of the feature within which the 'Pending Configuration' for the feature exists. ")
_CfsPendingConfOwnerAddrType_Type = InetAddressType
_CfsPendingConfOwnerAddrType_Object = MibTableColumn
cfsPendingConfOwnerAddrType = _CfsPendingConfOwnerAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 2, 1, 3),
    _CfsPendingConfOwnerAddrType_Type()
)
cfsPendingConfOwnerAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfsPendingConfOwnerAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cfsPendingConfOwnerAddrType.setDescription("The type of address of the device in the fabric where the 'Pending Configuration' exists for the feature within this scope. ")
_CfsPendingConfOwnerAddr_Type = InetAddress
_CfsPendingConfOwnerAddr_Object = MibTableColumn
cfsPendingConfOwnerAddr = _CfsPendingConfOwnerAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 2, 1, 4),
    _CfsPendingConfOwnerAddr_Type()
)
cfsPendingConfOwnerAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfsPendingConfOwnerAddr.setStatus("current")
if mibBuilder.loadTexts:
    cfsPendingConfOwnerAddr.setDescription("The address of the device in the fabric where the 'Pending Configuration' exists for the feature within this scope. The type of address of an instance of this object is determined by the value of the corresponding instance of cfsPendingConfOwnerAddrType. ")


class _CfsPendingConfOwnerIDType_Type(Bits):
    """Custom type cfsPendingConfOwnerIDType based on Bits"""
    namedValues = NamedValues(
        *(("other", 0),
          ("snmpCommunityName", 1),
          ("snmpv3SecurityName", 2),
          ("cliLoginName", 3))
    )

_CfsPendingConfOwnerIDType_Type.__name__ = "Bits"
_CfsPendingConfOwnerIDType_Object = MibTableColumn
cfsPendingConfOwnerIDType = _CfsPendingConfOwnerIDType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 2, 1, 5),
    _CfsPendingConfOwnerIDType_Type()
)
cfsPendingConfOwnerIDType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfsPendingConfOwnerIDType.setStatus("current")
if mibBuilder.loadTexts:
    cfsPendingConfOwnerIDType.setReference(" - 'securityName' is defined in RFC 3411, section 3.2.2 - 'snmpCommunityName' as defined in RFC3584 ")
if mibBuilder.loadTexts:
    cfsPendingConfOwnerIDType.setDescription("The value of this object indicates the type of the value of the corresponding instance of 'cfsPendingConfOwnerID': 'other' - indicates that the value of 'cfsPendingConfOwnerID' is other than any of the enumerations defined 'snmpCommunityName' - indicates that the value of 'cfsPendingConfOwnerID' is 'snmpCommunityName' of SNMPv1/ SNMPv2c 'snmpv3SecurityName' - indicate that the value of 'cfsPendingConfOwnerID' is 'securityName' of SNMPv3 user 'cliLoginName' - indicates that the value of 'cfsPendingConfOwnerID' is CLI 'User Login Name' of CLI user ")
_CfsPendingConfOwnerID_Type = SnmpAdminString
_CfsPendingConfOwnerID_Object = MibTableColumn
cfsPendingConfOwnerID = _CfsPendingConfOwnerID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 2, 1, 6),
    _CfsPendingConfOwnerID_Type()
)
cfsPendingConfOwnerID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfsPendingConfOwnerID.setStatus("current")
if mibBuilder.loadTexts:
    cfsPendingConfOwnerID.setDescription("A human readable string representing the identity of the owner of the 'Pending Configuration' that exists in the device represented by the values of corresponding instance of cfsPendingConfOwnerAddrType and cfsPendingConfOwnerAddr. The value of the corresponding instance of cfsPendingConfOwnerIDType indicates the type of the value of this object. ")
_CfsMergeStatusTable_Object = MibTable
cfsMergeStatusTable = _CfsMergeStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 3)
)
if mibBuilder.loadTexts:
    cfsMergeStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    cfsMergeStatusTable.setDescription("This table provides status of the 'Fabric Merge' on the CFS capable features within the context of a scope. This table will have entries only for those features for which CFS fabric distribution is enabled and 'Fabric Merge' is supported. ")
_CfsMergeStatusEntry_Object = MibTableRow
cfsMergeStatusEntry = _CfsMergeStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 3, 1)
)
cfsMergeStatusEntry.setIndexNames(
    (0, "CISCO-CFS-MIB", "cfsFeatureOpName"),
    (0, "CISCO-CFS-MIB", "cfsMergeStatusScopeType"),
    (0, "CISCO-CFS-MIB", "cfsMergeStatusScopeVal"),
)
if mibBuilder.loadTexts:
    cfsMergeStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfsMergeStatusEntry.setDescription("A conceptual row in the cfsMergeStatusTable. Each row represents a CFS capable feature within the context of the combination of scope type and scope value in the system. ")
_CfsMergeStatusScopeType_Type = CiscoCFSScopeType
_CfsMergeStatusScopeType_Object = MibTableColumn
cfsMergeStatusScopeType = _CfsMergeStatusScopeType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 3, 1, 1),
    _CfsMergeStatusScopeType_Type()
)
cfsMergeStatusScopeType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfsMergeStatusScopeType.setStatus("current")
if mibBuilder.loadTexts:
    cfsMergeStatusScopeType.setDescription("This indicates the type of the cfsMergeStatusScopeVal. ")


class _CfsMergeStatusScopeVal_Type(CiscoCFSScopeValue):
    """Custom type cfsMergeStatusScopeVal based on CiscoCFSScopeValue"""
    subtypeSpec = CiscoCFSScopeValue.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CfsMergeStatusScopeVal_Type.__name__ = "CiscoCFSScopeValue"
_CfsMergeStatusScopeVal_Object = MibTableColumn
cfsMergeStatusScopeVal = _CfsMergeStatusScopeVal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 3, 1, 2),
    _CfsMergeStatusScopeVal_Type()
)
cfsMergeStatusScopeVal.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfsMergeStatusScopeVal.setStatus("current")
if mibBuilder.loadTexts:
    cfsMergeStatusScopeVal.setDescription("The CFS scope value used with cfsMergeStatusScopeType. This indicates the scope of the feature within which the 'Fabric Merge' for the feature has occurred. ")


class _CfsMergeStatusValue_Type(Integer32):
    """Custom type cfsMergeStatusValue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("success", 1),
          ("inProgress", 2),
          ("failure", 3),
          ("waiting", 4),
          ("other", 5))
    )


_CfsMergeStatusValue_Type.__name__ = "Integer32"
_CfsMergeStatusValue_Object = MibTableColumn
cfsMergeStatusValue = _CfsMergeStatusValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 3, 1, 3),
    _CfsMergeStatusValue_Type()
)
cfsMergeStatusValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfsMergeStatusValue.setStatus("current")
if mibBuilder.loadTexts:
    cfsMergeStatusValue.setDescription("The result of the last 'Fabric Merge' for the feature within the context of the combination of 'cfsMergeStatusScopeType' and 'cfsMergeStatusScopeVal' in the system: 'success' - Fabric Merge successfully completed 'inProgress' - Fabric Merge in progress 'failure' - Fabric Merge failed 'waiting' - Waiting for existing Merge conflict to be cleared 'other' - None of the other values of this enumeration The value of this object is 'inProgress' when the local device is part of a fabric that is in the process of merging with another fabric. The value of this object is 'waiting' when this local device is waiting for any existing 'Fabric Merge Conflict' to be resolved before it initiates the new instance of 'Fabric Merge'. ")
_CfsMergeMembersTable_Object = MibTable
cfsMergeMembersTable = _CfsMergeMembersTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 4)
)
if mibBuilder.loadTexts:
    cfsMergeMembersTable.setStatus("current")
if mibBuilder.loadTexts:
    cfsMergeMembersTable.setDescription("This table provides a list of devices in the local/ remote fabric after 'Fabric Merge' on a per CFS capable feature basis within the context of a scope. This table will have entries only for those features for which CFS fabric distribution is enabled and 'Fabric Merge' is supported. ")
_CfsMergeMembersEntry_Object = MibTableRow
cfsMergeMembersEntry = _CfsMergeMembersEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 4, 1)
)
cfsMergeMembersEntry.setIndexNames(
    (0, "CISCO-CFS-MIB", "cfsFeatureOpName"),
    (0, "CISCO-CFS-MIB", "cfsMergeStatusScopeType"),
    (0, "CISCO-CFS-MIB", "cfsMergeStatusScopeVal"),
    (0, "CISCO-CFS-MIB", "cfsMergeMemberAddrType"),
    (0, "CISCO-CFS-MIB", "cfsMergeMemberAddr"),
)
if mibBuilder.loadTexts:
    cfsMergeMembersEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfsMergeMembersEntry.setDescription("A conceptual row in the 'cfsMergeMembersTable'. Each row represents a device in the local/remote fabric supporting CFS capable feature within the context of a scope in the system. ")
_CfsMergeMemberAddrType_Type = InetAddressType
_CfsMergeMemberAddrType_Object = MibTableColumn
cfsMergeMemberAddrType = _CfsMergeMemberAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 4, 1, 1),
    _CfsMergeMemberAddrType_Type()
)
cfsMergeMemberAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfsMergeMemberAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cfsMergeMemberAddrType.setDescription("The type of the address of the device in the fabric which has participated in the 'Fabric Merge' within the context of a CFS feature and scope. ")


class _CfsMergeMemberAddr_Type(InetAddress):
    """Custom type cfsMergeMemberAddr based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CfsMergeMemberAddr_Type.__name__ = "InetAddress"
_CfsMergeMemberAddr_Object = MibTableColumn
cfsMergeMemberAddr = _CfsMergeMemberAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 4, 1, 2),
    _CfsMergeMemberAddr_Type()
)
cfsMergeMemberAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfsMergeMemberAddr.setStatus("current")
if mibBuilder.loadTexts:
    cfsMergeMemberAddr.setDescription("The address of the device in the fabric which has participated in the 'Fabric Merge' within the context of a CFS feature and scope. The type of address of an instance of this object is determined by the value of the corresponding instance of cfsMergeMemberAddrType. ")


class _CfsMergeMemberFabricType_Type(Integer32):
    """Custom type cfsMergeMemberFabricType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("local", 2),
          ("remote", 3))
    )


_CfsMergeMemberFabricType_Type.__name__ = "Integer32"
_CfsMergeMemberFabricType_Object = MibTableColumn
cfsMergeMemberFabricType = _CfsMergeMemberFabricType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 4, 1, 3),
    _CfsMergeMemberFabricType_Type()
)
cfsMergeMemberFabricType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfsMergeMemberFabricType.setStatus("current")
if mibBuilder.loadTexts:
    cfsMergeMemberFabricType.setDescription("The type of the fabric to which the device belongs to, during/after the 'Fabric Merge'. The fabric to which the local device is attached to is referred to as 'local fabric'. The fabric which attempted to merge with the local fabric is referred to as 'remote fabric'. When the value of the corresponding instance of cfsMergeStatusValue is 'successful' or 'waiting', all the devices will be in a single 'CFS fabric' and belong to the 'local' fabric. When the value of the corresponding instance of cfsMergeStatusValue is 'failure' or 'inProgress', the devices in the other fabric which attempted 'Fabric Merge' are marked as 'remote'. ")


class _CfsMergeMemberRole_Type(Integer32):
    """Custom type cfsMergeMemberRole based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("master", 2),
          ("peer", 3))
    )


_CfsMergeMemberRole_Type.__name__ = "Integer32"
_CfsMergeMemberRole_Object = MibTableColumn
cfsMergeMemberRole = _CfsMergeMemberRole_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 4, 1, 4),
    _CfsMergeMemberRole_Type()
)
cfsMergeMemberRole.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfsMergeMemberRole.setStatus("current")
if mibBuilder.loadTexts:
    cfsMergeMemberRole.setDescription("The role of the device during the 'Fabric Merge'. In case of a successful fabric merge/stable fabric only one device can be a 'master'. In case of a fabric merge failure, there can be multiple 'master' devices, corresponding to each of the fabric fragments. All other devices which are not 'master' assume the role of a 'peer'. The algorithm for the selection of the 'Merge Master' device within a stable fabric is platform specific. ")
_CfsPeersTable_Object = MibTable
cfsPeersTable = _CfsPeersTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 5)
)
if mibBuilder.loadTexts:
    cfsPeersTable.setStatus("current")
if mibBuilder.loadTexts:
    cfsPeersTable.setDescription("This table provides list of devices in a stable fabric. This table is populated with the entries only when the CFS discovery cycle is successfully completed. ")
_CfsPeersEntry_Object = MibTableRow
cfsPeersEntry = _CfsPeersEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 5, 1)
)
cfsPeersEntry.setIndexNames(
    (0, "CISCO-CFS-MIB", "cfsPeerAddrType"),
    (0, "CISCO-CFS-MIB", "cfsPeerAddr"),
)
if mibBuilder.loadTexts:
    cfsPeersEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfsPeersEntry.setDescription("A conceptual row in the 'cfsPeersTable'. Each row represents a device in a stable fabric supporting CFS capability. ")
_CfsPeerAddrType_Type = InetAddressType
_CfsPeerAddrType_Object = MibTableColumn
cfsPeerAddrType = _CfsPeerAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 5, 1, 1),
    _CfsPeerAddrType_Type()
)
cfsPeerAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfsPeerAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cfsPeerAddrType.setDescription("The type of the address of the CFS capable device in the fabric. ")


class _CfsPeerAddr_Type(InetAddress):
    """Custom type cfsPeerAddr based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CfsPeerAddr_Type.__name__ = "InetAddress"
_CfsPeerAddr_Object = MibTableColumn
cfsPeerAddr = _CfsPeerAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 5, 1, 2),
    _CfsPeerAddr_Type()
)
cfsPeerAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfsPeerAddr.setStatus("current")
if mibBuilder.loadTexts:
    cfsPeerAddr.setDescription("The address of a CFS capable device in the fabric. The type of address of an instance of this object is determined by the value of the corresponding instance of cfsPeerAddrType. ")
_CfsFeaturePeersTable_Object = MibTable
cfsFeaturePeersTable = _CfsFeaturePeersTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 6)
)
if mibBuilder.loadTexts:
    cfsFeaturePeersTable.setStatus("current")
if mibBuilder.loadTexts:
    cfsFeaturePeersTable.setDescription("This table provides list of devices in a stable fabric on per CFS capable feature basis. ")
_CfsFeaturePeersEntry_Object = MibTableRow
cfsFeaturePeersEntry = _CfsFeaturePeersEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 6, 1)
)
cfsFeaturePeersEntry.setIndexNames(
    (0, "CISCO-CFS-MIB", "cfsFeatureOpName"),
    (0, "CISCO-CFS-MIB", "cfsFeaturePeersScopeType"),
    (0, "CISCO-CFS-MIB", "cfsFeaturePeersScopeVal"),
    (0, "CISCO-CFS-MIB", "cfsFeaturePeersAddrType"),
    (0, "CISCO-CFS-MIB", "cfsFeaturePeersAddr"),
)
if mibBuilder.loadTexts:
    cfsFeaturePeersEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfsFeaturePeersEntry.setDescription("A conceptual row in the 'cfsMergeMembersTable'. Each row represents a device in a stable fabric supporting CFS capable feature within the context of a scope in the system. ")
_CfsFeaturePeersScopeType_Type = CiscoCFSScopeType
_CfsFeaturePeersScopeType_Object = MibTableColumn
cfsFeaturePeersScopeType = _CfsFeaturePeersScopeType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 6, 1, 1),
    _CfsFeaturePeersScopeType_Type()
)
cfsFeaturePeersScopeType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfsFeaturePeersScopeType.setStatus("current")
if mibBuilder.loadTexts:
    cfsFeaturePeersScopeType.setDescription("This indicates the type of the cfsFeaturePeersScopeVal. ")


class _CfsFeaturePeersScopeVal_Type(CiscoCFSScopeValue):
    """Custom type cfsFeaturePeersScopeVal based on CiscoCFSScopeValue"""
    subtypeSpec = CiscoCFSScopeValue.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CfsFeaturePeersScopeVal_Type.__name__ = "CiscoCFSScopeValue"
_CfsFeaturePeersScopeVal_Object = MibTableColumn
cfsFeaturePeersScopeVal = _CfsFeaturePeersScopeVal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 6, 1, 2),
    _CfsFeaturePeersScopeVal_Type()
)
cfsFeaturePeersScopeVal.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfsFeaturePeersScopeVal.setStatus("current")
if mibBuilder.loadTexts:
    cfsFeaturePeersScopeVal.setDescription("The CFS scope value used with cfsFeaturePeersScopeType. This indicates the scope of the feature within which the device exists in the fabric. ")
_CfsFeaturePeersAddrType_Type = InetAddressType
_CfsFeaturePeersAddrType_Object = MibTableColumn
cfsFeaturePeersAddrType = _CfsFeaturePeersAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 6, 1, 3),
    _CfsFeaturePeersAddrType_Type()
)
cfsFeaturePeersAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfsFeaturePeersAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cfsFeaturePeersAddrType.setDescription("The type of the address of a peer device in the fabric for a CFS capable feature within the context of a scope. ")


class _CfsFeaturePeersAddr_Type(InetAddress):
    """Custom type cfsFeaturePeersAddr based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CfsFeaturePeersAddr_Type.__name__ = "InetAddress"
_CfsFeaturePeersAddr_Object = MibTableColumn
cfsFeaturePeersAddr = _CfsFeaturePeersAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 6, 1, 4),
    _CfsFeaturePeersAddr_Type()
)
cfsFeaturePeersAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfsFeaturePeersAddr.setStatus("current")
if mibBuilder.loadTexts:
    cfsFeaturePeersAddr.setDescription("The address of a peer device in the fabric for a CFS capable feature within the context of a scope. The type of address of an instance of this object is determined by the value of the corresponding instance of cfsFeaturePeersAddrType. ")
_CfsFeatureOpExtTable_Object = MibTable
cfsFeatureOpExtTable = _CfsFeatureOpExtTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 7)
)
if mibBuilder.loadTexts:
    cfsFeatureOpExtTable.setStatus("current")
if mibBuilder.loadTexts:
    cfsFeatureOpExtTable.setDescription("This table lists all the CFS capable features in the local device and provides: - the information of the result of the last CFS action triggered on the CFS capable feature within the context of a scope - control flag to specify the source of 'configuration view', within the context of a scope of the CFS capable feature The last action corresponds to the action triggered on a CFS capable feature using the cfsFeatureOpAction of the cfsFeatureOpTable. ")
_CfsFeatureOpExtEntry_Object = MibTableRow
cfsFeatureOpExtEntry = _CfsFeatureOpExtEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 7, 1)
)
cfsFeatureOpExtEntry.setIndexNames(
    (0, "CISCO-CFS-MIB", "cfsFeatureOpName"),
    (0, "CISCO-CFS-MIB", "cfsFeatureOpExtScopeType"),
    (0, "CISCO-CFS-MIB", "cfsFeatureOpExtScopeVal"),
)
if mibBuilder.loadTexts:
    cfsFeatureOpExtEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfsFeatureOpExtEntry.setDescription("A conceptual row in the cfsFeatureOpExtTable. Each row represents a CFS capable feature within the context of the combination of scope type and scope value in the system. The combination of cfsFeatureOpExtScopeType and cfsFeatureOpExtScopeVal forms a scope context within which a CFS operation was performed on CFS capable feature using the cfsFeatureOpScopeType and cfsFeatureOpScopeVal of cfsFeatureOpTable. ")
_CfsFeatureOpExtScopeType_Type = CiscoCFSScopeType
_CfsFeatureOpExtScopeType_Object = MibTableColumn
cfsFeatureOpExtScopeType = _CfsFeatureOpExtScopeType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 7, 1, 1),
    _CfsFeatureOpExtScopeType_Type()
)
cfsFeatureOpExtScopeType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfsFeatureOpExtScopeType.setStatus("current")
if mibBuilder.loadTexts:
    cfsFeatureOpExtScopeType.setDescription("This indicates the type of the cfsFeatureOpExtScopeVal. ")


class _CfsFeatureOpExtScopeVal_Type(CiscoCFSScopeValue):
    """Custom type cfsFeatureOpExtScopeVal based on CiscoCFSScopeValue"""
    subtypeSpec = CiscoCFSScopeValue.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CfsFeatureOpExtScopeVal_Type.__name__ = "CiscoCFSScopeValue"
_CfsFeatureOpExtScopeVal_Object = MibTableColumn
cfsFeatureOpExtScopeVal = _CfsFeatureOpExtScopeVal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 7, 1, 2),
    _CfsFeatureOpExtScopeVal_Type()
)
cfsFeatureOpExtScopeVal.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfsFeatureOpExtScopeVal.setStatus("current")
if mibBuilder.loadTexts:
    cfsFeatureOpExtScopeVal.setDescription("The CFS feature scope value to be used with cfsFeatureOpExtScopeType. ")
_CfsFeatureOpExtLastAction_Type = CiscoCFSAction
_CfsFeatureOpExtLastAction_Object = MibTableColumn
cfsFeatureOpExtLastAction = _CfsFeatureOpExtLastAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 7, 1, 3),
    _CfsFeatureOpExtLastAction_Type()
)
cfsFeatureOpExtLastAction.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfsFeatureOpExtLastAction.setStatus("current")
if mibBuilder.loadTexts:
    cfsFeatureOpExtLastAction.setDescription("The last action performed on this feature within the context of a scope. If no action has been triggered for the feature since the last reboot of the system, then retrieving the value of this object will return 'noop'. ")
_CfsFeatureOpExtLastActionResult_Type = CiscoCFSFeatureActionResult
_CfsFeatureOpExtLastActionResult_Object = MibTableColumn
cfsFeatureOpExtLastActionResult = _CfsFeatureOpExtLastActionResult_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 7, 1, 4),
    _CfsFeatureOpExtLastActionResult_Type()
)
cfsFeatureOpExtLastActionResult.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfsFeatureOpExtLastActionResult.setStatus("current")
if mibBuilder.loadTexts:
    cfsFeatureOpExtLastActionResult.setDescription("The result of the execution of the last action (represented by the value of cfsFeatureOpExtLastAction) for the feature. ")
_CfsFeatureOpExtLastFailureReason_Type = SnmpAdminString
_CfsFeatureOpExtLastFailureReason_Object = MibTableColumn
cfsFeatureOpExtLastFailureReason = _CfsFeatureOpExtLastFailureReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 7, 1, 5),
    _CfsFeatureOpExtLastFailureReason_Type()
)
cfsFeatureOpExtLastFailureReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfsFeatureOpExtLastFailureReason.setStatus("current")
if mibBuilder.loadTexts:
    cfsFeatureOpExtLastFailureReason.setDescription("The failure reason description for the failed execution of last action performed on this feature. If the corresponding instance of cfsFeatureOpExtLastActionResult has the value 'actionFailed', then this object contains the reason as to why it failed. Otherwise, the value of this object is a zero-length string. ")


class _CfsFeatureOpExtShowCfgOption_Type(Integer32):
    """Custom type cfsFeatureOpExtShowCfgOption based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("runningConfig", 1),
          ("pendingConfig", 2))
    )


_CfsFeatureOpExtShowCfgOption_Type.__name__ = "Integer32"
_CfsFeatureOpExtShowCfgOption_Object = MibTableColumn
cfsFeatureOpExtShowCfgOption = _CfsFeatureOpExtShowCfgOption_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 7, 1, 6),
    _CfsFeatureOpExtShowCfgOption_Type()
)
cfsFeatureOpExtShowCfgOption.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cfsFeatureOpExtShowCfgOption.setStatus("current")
if mibBuilder.loadTexts:
    cfsFeatureOpExtShowCfgOption.setDescription("This object provides a means for management applications to either view the contents of 'Running Configuration' or 'Pending Configuration'. When the value of this object is 'runningConfig', all the subsequent configuration retrieval for this feature within the specified context of the scope will be from 'Running Configuration' on the local device. When the value of this object is 'pendingConfig', all the subsequent configuration retrieval for this feature within the specified context of the scope will be from 'Pending Configuration' on the local device. The value of this object is meaningful only when the value of the corresponding instance of 'cfsFeatureOpStatus' is 'enabled'. The agent is not required to retain the modified value of this object across the agent restart. ")
_CfsFeatureOpExtLastActionTime_Type = TimeStamp
_CfsFeatureOpExtLastActionTime_Object = MibTableColumn
cfsFeatureOpExtLastActionTime = _CfsFeatureOpExtLastActionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 1, 7, 1, 7),
    _CfsFeatureOpExtLastActionTime_Type()
)
cfsFeatureOpExtLastActionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfsFeatureOpExtLastActionTime.setStatus("current")
if mibBuilder.loadTexts:
    cfsFeatureOpExtLastActionTime.setDescription("Time stamp of the last action performed. If no action has been triggered for the feature (i.e cfsFeatureOpExtLastAction equal to one '1') since the last reboot of the system, the value zero will be returned. ")
_CfsNotifObjects_ObjectIdentity = ObjectIdentity
cfsNotifObjects = _CfsNotifObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 2)
)


class _CfsMergeFailFeatureName_Type(SnmpAdminString):
    """Custom type cfsMergeFailFeatureName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CfsMergeFailFeatureName_Type.__name__ = "SnmpAdminString"
_CfsMergeFailFeatureName_Object = MibScalar
cfsMergeFailFeatureName = _CfsMergeFailFeatureName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 2, 1),
    _CfsMergeFailFeatureName_Type()
)
cfsMergeFailFeatureName.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cfsMergeFailFeatureName.setStatus("current")
if mibBuilder.loadTexts:
    cfsMergeFailFeatureName.setDescription("A human readable string value uniquely identifying the name of this feature for which the 'Merge Failure' occurred. ")
_CfsMergeFailScopeType_Type = CiscoCFSScopeType
_CfsMergeFailScopeType_Object = MibScalar
cfsMergeFailScopeType = _CfsMergeFailScopeType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 2, 2),
    _CfsMergeFailScopeType_Type()
)
cfsMergeFailScopeType.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cfsMergeFailScopeType.setStatus("current")
if mibBuilder.loadTexts:
    cfsMergeFailScopeType.setDescription("The value of this object indicates the type of the value of 'cfsMergeFailScopeVal'. ")


class _CfsMergeFailScopeVal_Type(CiscoCFSScopeValue):
    """Custom type cfsMergeFailScopeVal based on CiscoCFSScopeValue"""
    subtypeSpec = CiscoCFSScopeValue.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CfsMergeFailScopeVal_Type.__name__ = "CiscoCFSScopeValue"
_CfsMergeFailScopeVal_Object = MibScalar
cfsMergeFailScopeVal = _CfsMergeFailScopeVal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 2, 3),
    _CfsMergeFailScopeVal_Type()
)
cfsMergeFailScopeVal.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cfsMergeFailScopeVal.setStatus("current")
if mibBuilder.loadTexts:
    cfsMergeFailScopeVal.setDescription("The value of this object indicates the scope of the feature ('cfsMergeFailFeatureName') within which the 'Merge Failure' occurred. ")
_CfsMergeFailReasonDescription_Type = SnmpAdminString
_CfsMergeFailReasonDescription_Object = MibScalar
cfsMergeFailReasonDescription = _CfsMergeFailReasonDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 2, 4),
    _CfsMergeFailReasonDescription_Type()
)
cfsMergeFailReasonDescription.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cfsMergeFailReasonDescription.setStatus("current")
if mibBuilder.loadTexts:
    cfsMergeFailReasonDescription.setDescription("The failure reason description for the 'Merge Failure'")
_CfsDiscoveryObjects_ObjectIdentity = ObjectIdentity
cfsDiscoveryObjects = _CfsDiscoveryObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 3)
)


class _CfsStartPeersDiscovery_Type(Integer32):
    """Custom type cfsStartPeersDiscovery based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("startDiscovery", 1),
          ("noOp", 2))
    )


_CfsStartPeersDiscovery_Type.__name__ = "Integer32"
_CfsStartPeersDiscovery_Object = MibScalar
cfsStartPeersDiscovery = _CfsStartPeersDiscovery_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 3, 1),
    _CfsStartPeersDiscovery_Type()
)
cfsStartPeersDiscovery.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cfsStartPeersDiscovery.setStatus("current")
if mibBuilder.loadTexts:
    cfsStartPeersDiscovery.setDescription("This object specifies whether a discovery cycle should be started by the CFS to discover all the 'peers' in the fabric. When the value of this object is set to 'startDiscovery', the discovery of the CFS capable devices in the fabric is started by the CFS. On successful completion of the discovery, the entries in the 'cfsPeersTable' will be populated. When the value of cfsPeersDiscoveryResult is 'inProgress', setting the value of this object to 'startDiscovery' results in an error. No action is taken if this object is set to 'noOp'. The value of this object when read is always 'noOp'. ")


class _CfsPeersDiscoveryResult_Type(Integer32):
    """Custom type cfsPeersDiscoveryResult based on Integer32"""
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
        *(("notInitiated", 1),
          ("inProgress", 2),
          ("successful", 3),
          ("failed", 4))
    )


_CfsPeersDiscoveryResult_Type.__name__ = "Integer32"
_CfsPeersDiscoveryResult_Object = MibScalar
cfsPeersDiscoveryResult = _CfsPeersDiscoveryResult_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 3, 2),
    _CfsPeersDiscoveryResult_Type()
)
cfsPeersDiscoveryResult.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfsPeersDiscoveryResult.setStatus("current")
if mibBuilder.loadTexts:
    cfsPeersDiscoveryResult.setDescription("This object represents the result of the last discovery command issued by way of setting the value of cfsStartPeersDiscovery to 'startDiscovery'. When the CFS discovery was never initiated using the cfsStartPeersDiscovery, the value of this object is 'notInitiated'. When the value of this object is 'notInitiated', the management station needs initiate the discovery cycle by setting the value of cfsStartPeersDiscovery to 'startDiscovery'. If the value of this object is 'successful', then the cfsPeersTable is appropriately populated. ")
_CfsPeersDiscoveryFailureReason_Type = SnmpAdminString
_CfsPeersDiscoveryFailureReason_Object = MibScalar
cfsPeersDiscoveryFailureReason = _CfsPeersDiscoveryFailureReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 3, 3),
    _CfsPeersDiscoveryFailureReason_Type()
)
cfsPeersDiscoveryFailureReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfsPeersDiscoveryFailureReason.setStatus("current")
if mibBuilder.loadTexts:
    cfsPeersDiscoveryFailureReason.setDescription("The failure reason description for the last failed CFS peers discovery. If the value of cfsPeersDiscoveryResult object has the value 'failed', then the value of this object contains the reason as to why it failed. Otherwise, the value of this object is a zero-length string. ")
_CfsDistCtrlObjects_ObjectIdentity = ObjectIdentity
cfsDistCtrlObjects = _CfsDistCtrlObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 4)
)


class _CfsDistCtrl_Type(Integer32):
    """Custom type cfsDistCtrl based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enable", 1),
          ("disable", 2))
    )


_CfsDistCtrl_Type.__name__ = "Integer32"
_CfsDistCtrl_Object = MibScalar
cfsDistCtrl = _CfsDistCtrl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 4, 1),
    _CfsDistCtrl_Type()
)
cfsDistCtrl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cfsDistCtrl.setStatus("current")
if mibBuilder.loadTexts:
    cfsDistCtrl.setDescription("The object to control CFS for distribution. On setting the value of this object to 'enable', CFS will be ready for distribution of the data across the fabric. On setting the value of this object to 'disable', CFS will disable its capability to distribute the data across the fabric. The CFS continues to honour distribution requests from the CFS capable features of the local device, with the scope of the distribution limited only to the local device and not fabric wide. The value of the object when read, reflects the current operating state of the CFS. ")
_CfsDistCtrlTable_Object = MibTable
cfsDistCtrlTable = _CfsDistCtrlTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 4, 2)
)
if mibBuilder.loadTexts:
    cfsDistCtrlTable.setStatus("current")
if mibBuilder.loadTexts:
    cfsDistCtrlTable.setDescription("The table to control CFS for distribution over IP. ")
_CfsDistCtrlEntry_Object = MibTableRow
cfsDistCtrlEntry = _CfsDistCtrlEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 4, 2, 1)
)
cfsDistCtrlEntry.setIndexNames(
    (0, "CISCO-CFS-MIB", "cfsDistCtrlAddrType"),
)
if mibBuilder.loadTexts:
    cfsDistCtrlEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfsDistCtrlEntry.setDescription("An entry (conceptual row) in the cfsDistCtrlTable. Each row represents a configuration set required to control CFS for distribution over IP on each of the address families. ")
_CfsDistCtrlAddrType_Type = InetAddressType
_CfsDistCtrlAddrType_Object = MibTableColumn
cfsDistCtrlAddrType = _CfsDistCtrlAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 4, 2, 1, 1),
    _CfsDistCtrlAddrType_Type()
)
cfsDistCtrlAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfsDistCtrlAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cfsDistCtrlAddrType.setDescription("The type of multicast address to which the CFS distribution is restricted. Only the entries corresponding to the 'ipv4' and 'ipv6' internet address types exist in this table. ")
_CfsDistCtrlAddr_Type = InetAddress
_CfsDistCtrlAddr_Object = MibTableColumn
cfsDistCtrlAddr = _CfsDistCtrlAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 4, 2, 1, 2),
    _CfsDistCtrlAddr_Type()
)
cfsDistCtrlAddr.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cfsDistCtrlAddr.setStatus("current")
if mibBuilder.loadTexts:
    cfsDistCtrlAddr.setDescription("The multicast address domain to which the CFS distribution is restricted. The type of this address is determined by the instance identifier value of the cfsDistCtrlAddrType. There is a default multicast address for both IPv4 and IPv6 through which the Keep-alive messages are sent and received to discover the CFS capable switches over IP. All switches with similar multicast address form one CFS-over-IP fabric. The default multicast address for IPv4 is 239.255.70.83 and range supported is [239.255.0.0 - 239.255.255.255] The default multicast address for IPv6 is ff13::7743:4653 and the supported range is [ff13::0000:0000 - ff13::ffff:ffff] The value of this object can only be modified when the value of the corresponding instance of cfsDistCtrlAction is 'disable'. ")


class _CfsDistCtrlAction_Type(Integer32):
    """Custom type cfsDistCtrlAction based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enable", 1),
          ("disable", 2))
    )


_CfsDistCtrlAction_Type.__name__ = "Integer32"
_CfsDistCtrlAction_Object = MibTableColumn
cfsDistCtrlAction = _CfsDistCtrlAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 1, 4, 2, 1, 3),
    _CfsDistCtrlAction_Type()
)
cfsDistCtrlAction.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cfsDistCtrlAction.setStatus("current")
if mibBuilder.loadTexts:
    cfsDistCtrlAction.setDescription("This object specifies the current operating mode employed in CFS for distribution over the corresponding type of Internet address. By setting the value of this object to 'enable', CFS will enable its capability to distribute the application data across the fabric over the corresponding type of Internet address. By setting the value of this object to 'disable', CFS will disable its capability to distribute the data across the fabric over the corresponding type of Internet address. Only one instance of this object can have the value of 'enable' among all the conceptual rows. ")
_CiscoCFSMIBConformance_ObjectIdentity = ObjectIdentity
ciscoCFSMIBConformance = _CiscoCFSMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 2)
)
_CiscoCFSMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoCFSMIBCompliances = _CiscoCFSMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 2, 1)
)
_CiscoCFSMIBGroups_ObjectIdentity = ObjectIdentity
ciscoCFSMIBGroups = _CiscoCFSMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 2, 2)
)

# Managed Objects groups

cfsFeatureOpGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 2, 2, 1)
)
cfsFeatureOpGroup.setObjects(
      *(("CISCO-CFS-MIB", "cfsFeatureOpAction"),
        ("CISCO-CFS-MIB", "cfsFeatureOpScopeType"),
        ("CISCO-CFS-MIB", "cfsFeatureOpScopeVal"),
        ("CISCO-CFS-MIB", "cfsFeatureOpLastAction"),
        ("CISCO-CFS-MIB", "cfsFeatureOpLastScopeType"),
        ("CISCO-CFS-MIB", "cfsFeatureOpLastScopeVal"),
        ("CISCO-CFS-MIB", "cfsFeatureOpLastActionResult"),
        ("CISCO-CFS-MIB", "cfsFeatureOpLastFailureReason"),
        ("CISCO-CFS-MIB", "cfsFeatureOpShowCfgOption"),
        ("CISCO-CFS-MIB", "cfsFeatureOpStatus"),
        ("CISCO-CFS-MIB", "cfsMergeStatusValue"))
)
if mibBuilder.loadTexts:
    cfsFeatureOpGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cfsFeatureOpGroup.setDescription("A collection of objects for configurations of the CFS capable features. ")

cfsPendingConfOwnerGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 2, 2, 2)
)
cfsPendingConfOwnerGroup.setObjects(
      *(("CISCO-CFS-MIB", "cfsPendingConfOwnerAddrType"),
        ("CISCO-CFS-MIB", "cfsPendingConfOwnerAddr"),
        ("CISCO-CFS-MIB", "cfsPendingConfOwnerIDType"),
        ("CISCO-CFS-MIB", "cfsPendingConfOwnerID"))
)
if mibBuilder.loadTexts:
    cfsPendingConfOwnerGroup.setStatus("current")
if mibBuilder.loadTexts:
    cfsPendingConfOwnerGroup.setDescription("A collection of objects for the 'Pending Configuration' owner details of the CFS capable features. ")

cfsFeatureNotifObjectsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 2, 2, 3)
)
cfsFeatureNotifObjectsGroup.setObjects(
      *(("CISCO-CFS-MIB", "cfsMergeFailFeatureName"),
        ("CISCO-CFS-MIB", "cfsMergeFailScopeType"),
        ("CISCO-CFS-MIB", "cfsMergeFailScopeVal"),
        ("CISCO-CFS-MIB", "cfsMergeFailReasonDescription"))
)
if mibBuilder.loadTexts:
    cfsFeatureNotifObjectsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cfsFeatureNotifObjectsGroup.setDescription("A collection of objects required for CFS notifications.")

cfsMembersGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 2, 2, 6)
)
cfsMembersGroup.setObjects(
      *(("CISCO-CFS-MIB", "cfsMergeMemberFabricType"),
        ("CISCO-CFS-MIB", "cfsMergeMemberRole"),
        ("CISCO-CFS-MIB", "cfsStartPeersDiscovery"),
        ("CISCO-CFS-MIB", "cfsPeersDiscoveryResult"),
        ("CISCO-CFS-MIB", "cfsPeersDiscoveryFailureReason"),
        ("CISCO-CFS-MIB", "cfsPeerAddr"),
        ("CISCO-CFS-MIB", "cfsFeaturePeersAddr"))
)
if mibBuilder.loadTexts:
    cfsMembersGroup.setStatus("current")
if mibBuilder.loadTexts:
    cfsMembersGroup.setDescription("A collection of objects for discovering list of devices in the fabric. ")

cfsFeatureOpExtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 2, 2, 7)
)
cfsFeatureOpExtGroup.setObjects(
      *(("CISCO-CFS-MIB", "cfsFeatureOpExtLastAction"),
        ("CISCO-CFS-MIB", "cfsFeatureOpExtLastActionResult"),
        ("CISCO-CFS-MIB", "cfsFeatureOpExtLastFailureReason"),
        ("CISCO-CFS-MIB", "cfsFeatureOpExtShowCfgOption"))
)
if mibBuilder.loadTexts:
    cfsFeatureOpExtGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cfsFeatureOpExtGroup.setDescription("A collection of objects for CFS action results. ")

cfsFeatureOpGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 2, 2, 9)
)
cfsFeatureOpGroupRev1.setObjects(
      *(("CISCO-CFS-MIB", "cfsFeatureOpAction"),
        ("CISCO-CFS-MIB", "cfsFeatureOpScopeType"),
        ("CISCO-CFS-MIB", "cfsFeatureOpScopeVal"),
        ("CISCO-CFS-MIB", "cfsFeatureOpLastAction"),
        ("CISCO-CFS-MIB", "cfsFeatureOpLastScopeType"),
        ("CISCO-CFS-MIB", "cfsFeatureOpLastScopeVal"),
        ("CISCO-CFS-MIB", "cfsFeatureOpLastActionResult"),
        ("CISCO-CFS-MIB", "cfsFeatureOpLastFailureReason"),
        ("CISCO-CFS-MIB", "cfsFeatureOpStatus"),
        ("CISCO-CFS-MIB", "cfsMergeStatusValue"))
)
if mibBuilder.loadTexts:
    cfsFeatureOpGroupRev1.setStatus("deprecated")
if mibBuilder.loadTexts:
    cfsFeatureOpGroupRev1.setDescription("A collection of objects for configurations of the CFS capable features. ")

cfsDistCtrlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 2, 2, 10)
)
cfsDistCtrlGroup.setObjects(
    ("CISCO-CFS-MIB", "cfsDistCtrl")
)
if mibBuilder.loadTexts:
    cfsDistCtrlGroup.setStatus("current")
if mibBuilder.loadTexts:
    cfsDistCtrlGroup.setDescription("A collection of objects for controlling the distribution capabilities of CFS. ")

cfsDistCtrlInetGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 2, 2, 11)
)
cfsDistCtrlInetGroup.setObjects(
      *(("CISCO-CFS-MIB", "cfsDistCtrlAddr"),
        ("CISCO-CFS-MIB", "cfsDistCtrlAction"))
)
if mibBuilder.loadTexts:
    cfsDistCtrlInetGroup.setStatus("current")
if mibBuilder.loadTexts:
    cfsDistCtrlInetGroup.setDescription("A collection of objects for controlling the per Internet address type distribution capabilities of CFS. ")

cfsFeatureOpGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 2, 2, 12)
)
cfsFeatureOpGroupRev2.setObjects(
      *(("CISCO-CFS-MIB", "cfsFeatureOpAction"),
        ("CISCO-CFS-MIB", "cfsFeatureOpScopeType"),
        ("CISCO-CFS-MIB", "cfsFeatureOpScopeVal"),
        ("CISCO-CFS-MIB", "cfsFeatureOpLastAction"),
        ("CISCO-CFS-MIB", "cfsFeatureOpLastScopeType"),
        ("CISCO-CFS-MIB", "cfsFeatureOpLastScopeVal"),
        ("CISCO-CFS-MIB", "cfsFeatureOpLastActionResult"),
        ("CISCO-CFS-MIB", "cfsFeatureOpLastFailureReason"),
        ("CISCO-CFS-MIB", "cfsFeatureOpStatus"),
        ("CISCO-CFS-MIB", "cfsMergeStatusValue"),
        ("CISCO-CFS-MIB", "cfsFeatureOpAttribs"))
)
if mibBuilder.loadTexts:
    cfsFeatureOpGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    cfsFeatureOpGroupRev2.setDescription("A collection of objects for configurations of the CFS capable features. ")

cfsFeatureOpExtGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 2, 2, 13)
)
cfsFeatureOpExtGroupRev1.setObjects(
      *(("CISCO-CFS-MIB", "cfsFeatureOpExtLastAction"),
        ("CISCO-CFS-MIB", "cfsFeatureOpExtLastActionTime"),
        ("CISCO-CFS-MIB", "cfsFeatureOpExtLastActionResult"),
        ("CISCO-CFS-MIB", "cfsFeatureOpExtLastFailureReason"),
        ("CISCO-CFS-MIB", "cfsFeatureOpExtShowCfgOption"))
)
if mibBuilder.loadTexts:
    cfsFeatureOpExtGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cfsFeatureOpExtGroupRev1.setDescription("A collection of objects for CFS action results. ")


# Notification objects

ciscoCFSFeatureActionNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 0, 1)
)
ciscoCFSFeatureActionNotif.setObjects(
      *(("CISCO-CFS-MIB", "cfsFeatureOpLastAction"),
        ("CISCO-CFS-MIB", "cfsFeatureOpLastScopeType"),
        ("CISCO-CFS-MIB", "cfsFeatureOpLastScopeVal"),
        ("CISCO-CFS-MIB", "cfsFeatureOpLastActionResult"))
)
if mibBuilder.loadTexts:
    ciscoCFSFeatureActionNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCFSFeatureActionNotif.setDescription("Notification to covey the information of the action performed on a CFS capable feature. This notification gets generated when : - a CFS operation action is triggered on CFS capable feature - the result of last action performed on the CFS capable feature changes. The 'cfsFeatureOpLastActionResult' indicates the new value of the last action result performed on the feature. ")

ciscoCFSMergeFailNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 0, 2)
)
ciscoCFSMergeFailNotif.setObjects(
      *(("CISCO-CFS-MIB", "cfsMergeFailFeatureName"),
        ("CISCO-CFS-MIB", "cfsMergeFailScopeType"),
        ("CISCO-CFS-MIB", "cfsMergeFailScopeVal"),
        ("CISCO-CFS-MIB", "cfsMergeFailReasonDescription"))
)
if mibBuilder.loadTexts:
    ciscoCFSMergeFailNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCFSMergeFailNotif.setDescription("Notification to convey the information of the 'Merge Failure' occurred in the fabric. This notification gets generated when the merge of the two fabrics fail for a CFS capable feature. ")

ciscoCFSDiscoveryCompleteNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 0, 3)
)
ciscoCFSDiscoveryCompleteNotif.setObjects(
      *(("CISCO-CFS-MIB", "cfsPeersDiscoveryResult"),
        ("CISCO-CFS-MIB", "cfsPeersDiscoveryFailureReason"))
)
if mibBuilder.loadTexts:
    ciscoCFSDiscoveryCompleteNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCFSDiscoveryCompleteNotif.setDescription("Notification to indicate that the CFS has completed discovering the CFS capable devices in the fabric. If the value of cfsPeersDiscoveryResult is 'successful', then the cfsPeersTable is appropriately populated. ")


# Notifications groups

cfsFeatureActionNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 2, 2, 4)
)
cfsFeatureActionNotifGroup.setObjects(
    ("CISCO-CFS-MIB", "ciscoCFSFeatureActionNotif")
)
if mibBuilder.loadTexts:
    cfsFeatureActionNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cfsFeatureActionNotifGroup.setDescription("A collection of notifications for the CFS actions on the CFS capable features. ")

cfsMergeFailNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 2, 2, 5)
)
cfsMergeFailNotifGroup.setObjects(
    ("CISCO-CFS-MIB", "ciscoCFSMergeFailNotif")
)
if mibBuilder.loadTexts:
    cfsMergeFailNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cfsMergeFailNotifGroup.setDescription("A collection of notifications for CFS fabric merge failures. ")

cfsPeerDiscoveryNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 2, 2, 8)
)
cfsPeerDiscoveryNotifGroup.setObjects(
    ("CISCO-CFS-MIB", "ciscoCFSDiscoveryCompleteNotif")
)
if mibBuilder.loadTexts:
    cfsPeerDiscoveryNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cfsPeerDiscoveryNotifGroup.setDescription("A collection of notifications for CFS peer discovery. ")


# Agent capabilities


# Module compliance

ciscoCFSMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 2, 1, 1)
)
ciscoCFSMIBCompliance.setObjects(
      *(("CISCO-CFS-MIB", "cfsFeatureOpGroup"),
        ("CISCO-CFS-MIB", "cfsPendingConfOwnerGroup"),
        ("CISCO-CFS-MIB", "cfsFeatureActionNotifGroup"),
        ("CISCO-CFS-MIB", "cfsFeatureNotifObjectsGroup"),
        ("CISCO-CFS-MIB", "cfsMergeFailNotifGroup"))
)
if mibBuilder.loadTexts:
    ciscoCFSMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoCFSMIBCompliance.setDescription("The compliance statement for entities which implement the CISCO-CFS-MIB. ")

ciscoCFSMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 2, 1, 2)
)
ciscoCFSMIBComplianceRev1.setObjects(
      *(("CISCO-CFS-MIB", "cfsFeatureOpGroupRev1"),
        ("CISCO-CFS-MIB", "cfsPendingConfOwnerGroup"),
        ("CISCO-CFS-MIB", "cfsFeatureActionNotifGroup"),
        ("CISCO-CFS-MIB", "cfsMembersGroup"),
        ("CISCO-CFS-MIB", "cfsPeerDiscoveryNotifGroup"),
        ("CISCO-CFS-MIB", "cfsFeatureOpExtGroup"),
        ("CISCO-CFS-MIB", "cfsFeatureNotifObjectsGroup"),
        ("CISCO-CFS-MIB", "cfsMergeFailNotifGroup"),
        ("CISCO-CFS-MIB", "cfsDistCtrlGroup"))
)
if mibBuilder.loadTexts:
    ciscoCFSMIBComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoCFSMIBComplianceRev1.setDescription("The compliance statement for entities which implement the CISCO-CFS-MIB. ")

ciscoCFSMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 2, 1, 3)
)
ciscoCFSMIBComplianceRev2.setObjects(
      *(("CISCO-CFS-MIB", "cfsFeatureOpGroupRev2"),
        ("CISCO-CFS-MIB", "cfsPendingConfOwnerGroup"),
        ("CISCO-CFS-MIB", "cfsFeatureActionNotifGroup"),
        ("CISCO-CFS-MIB", "cfsMembersGroup"),
        ("CISCO-CFS-MIB", "cfsPeerDiscoveryNotifGroup"),
        ("CISCO-CFS-MIB", "cfsFeatureOpExtGroup"),
        ("CISCO-CFS-MIB", "cfsFeatureNotifObjectsGroup"),
        ("CISCO-CFS-MIB", "cfsMergeFailNotifGroup"),
        ("CISCO-CFS-MIB", "cfsDistCtrlGroup"),
        ("CISCO-CFS-MIB", "cfsDistCtrlInetGroup"))
)
if mibBuilder.loadTexts:
    ciscoCFSMIBComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoCFSMIBComplianceRev2.setDescription("The compliance statement for entities which implement the CISCO-CFS-MIB. ")

ciscoCFSMIBComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 433, 2, 1, 4)
)
ciscoCFSMIBComplianceRev3.setObjects(
      *(("CISCO-CFS-MIB", "cfsFeatureOpGroupRev2"),
        ("CISCO-CFS-MIB", "cfsPendingConfOwnerGroup"),
        ("CISCO-CFS-MIB", "cfsFeatureActionNotifGroup"),
        ("CISCO-CFS-MIB", "cfsMembersGroup"),
        ("CISCO-CFS-MIB", "cfsPeerDiscoveryNotifGroup"),
        ("CISCO-CFS-MIB", "cfsFeatureOpExtGroupRev1"),
        ("CISCO-CFS-MIB", "cfsFeatureNotifObjectsGroup"),
        ("CISCO-CFS-MIB", "cfsMergeFailNotifGroup"),
        ("CISCO-CFS-MIB", "cfsDistCtrlGroup"),
        ("CISCO-CFS-MIB", "cfsDistCtrlInetGroup"))
)
if mibBuilder.loadTexts:
    ciscoCFSMIBComplianceRev3.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCFSMIBComplianceRev3.setDescription("The compliance statement for entities which implement the CISCO-CFS-MIB. ")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CFS-MIB",
    **{"CiscoCFSAction": CiscoCFSAction,
       "CiscoCFSFeatureStatus": CiscoCFSFeatureStatus,
       "CiscoCFSFeatureActionResult": CiscoCFSFeatureActionResult,
       "CiscoCFSScopeType": CiscoCFSScopeType,
       "CiscoCFSScopeValue": CiscoCFSScopeValue,
       "ciscoCFSMIB": ciscoCFSMIB,
       "ciscoCFSMIBNotifs": ciscoCFSMIBNotifs,
       "ciscoCFSFeatureActionNotif": ciscoCFSFeatureActionNotif,
       "ciscoCFSMergeFailNotif": ciscoCFSMergeFailNotif,
       "ciscoCFSDiscoveryCompleteNotif": ciscoCFSDiscoveryCompleteNotif,
       "ciscoCFSMIBObjects": ciscoCFSMIBObjects,
       "cfsFeature": cfsFeature,
       "cfsFeatureOpTable": cfsFeatureOpTable,
       "cfsFeatureOpEntry": cfsFeatureOpEntry,
       "cfsFeatureOpName": cfsFeatureOpName,
       "cfsFeatureOpAction": cfsFeatureOpAction,
       "cfsFeatureOpScopeType": cfsFeatureOpScopeType,
       "cfsFeatureOpScopeVal": cfsFeatureOpScopeVal,
       "cfsFeatureOpLastAction": cfsFeatureOpLastAction,
       "cfsFeatureOpLastScopeType": cfsFeatureOpLastScopeType,
       "cfsFeatureOpLastScopeVal": cfsFeatureOpLastScopeVal,
       "cfsFeatureOpLastActionResult": cfsFeatureOpLastActionResult,
       "cfsFeatureOpLastFailureReason": cfsFeatureOpLastFailureReason,
       "cfsFeatureOpShowCfgOption": cfsFeatureOpShowCfgOption,
       "cfsFeatureOpStatus": cfsFeatureOpStatus,
       "cfsFeatureOpAttribs": cfsFeatureOpAttribs,
       "cfsPendingConfOwnerTable": cfsPendingConfOwnerTable,
       "cfsPendingConfOwnerEntry": cfsPendingConfOwnerEntry,
       "cfsPendingConfOwnerScopeType": cfsPendingConfOwnerScopeType,
       "cfsPendingConfOwnerScopeVal": cfsPendingConfOwnerScopeVal,
       "cfsPendingConfOwnerAddrType": cfsPendingConfOwnerAddrType,
       "cfsPendingConfOwnerAddr": cfsPendingConfOwnerAddr,
       "cfsPendingConfOwnerIDType": cfsPendingConfOwnerIDType,
       "cfsPendingConfOwnerID": cfsPendingConfOwnerID,
       "cfsMergeStatusTable": cfsMergeStatusTable,
       "cfsMergeStatusEntry": cfsMergeStatusEntry,
       "cfsMergeStatusScopeType": cfsMergeStatusScopeType,
       "cfsMergeStatusScopeVal": cfsMergeStatusScopeVal,
       "cfsMergeStatusValue": cfsMergeStatusValue,
       "cfsMergeMembersTable": cfsMergeMembersTable,
       "cfsMergeMembersEntry": cfsMergeMembersEntry,
       "cfsMergeMemberAddrType": cfsMergeMemberAddrType,
       "cfsMergeMemberAddr": cfsMergeMemberAddr,
       "cfsMergeMemberFabricType": cfsMergeMemberFabricType,
       "cfsMergeMemberRole": cfsMergeMemberRole,
       "cfsPeersTable": cfsPeersTable,
       "cfsPeersEntry": cfsPeersEntry,
       "cfsPeerAddrType": cfsPeerAddrType,
       "cfsPeerAddr": cfsPeerAddr,
       "cfsFeaturePeersTable": cfsFeaturePeersTable,
       "cfsFeaturePeersEntry": cfsFeaturePeersEntry,
       "cfsFeaturePeersScopeType": cfsFeaturePeersScopeType,
       "cfsFeaturePeersScopeVal": cfsFeaturePeersScopeVal,
       "cfsFeaturePeersAddrType": cfsFeaturePeersAddrType,
       "cfsFeaturePeersAddr": cfsFeaturePeersAddr,
       "cfsFeatureOpExtTable": cfsFeatureOpExtTable,
       "cfsFeatureOpExtEntry": cfsFeatureOpExtEntry,
       "cfsFeatureOpExtScopeType": cfsFeatureOpExtScopeType,
       "cfsFeatureOpExtScopeVal": cfsFeatureOpExtScopeVal,
       "cfsFeatureOpExtLastAction": cfsFeatureOpExtLastAction,
       "cfsFeatureOpExtLastActionResult": cfsFeatureOpExtLastActionResult,
       "cfsFeatureOpExtLastFailureReason": cfsFeatureOpExtLastFailureReason,
       "cfsFeatureOpExtShowCfgOption": cfsFeatureOpExtShowCfgOption,
       "cfsFeatureOpExtLastActionTime": cfsFeatureOpExtLastActionTime,
       "cfsNotifObjects": cfsNotifObjects,
       "cfsMergeFailFeatureName": cfsMergeFailFeatureName,
       "cfsMergeFailScopeType": cfsMergeFailScopeType,
       "cfsMergeFailScopeVal": cfsMergeFailScopeVal,
       "cfsMergeFailReasonDescription": cfsMergeFailReasonDescription,
       "cfsDiscoveryObjects": cfsDiscoveryObjects,
       "cfsStartPeersDiscovery": cfsStartPeersDiscovery,
       "cfsPeersDiscoveryResult": cfsPeersDiscoveryResult,
       "cfsPeersDiscoveryFailureReason": cfsPeersDiscoveryFailureReason,
       "cfsDistCtrlObjects": cfsDistCtrlObjects,
       "cfsDistCtrl": cfsDistCtrl,
       "cfsDistCtrlTable": cfsDistCtrlTable,
       "cfsDistCtrlEntry": cfsDistCtrlEntry,
       "cfsDistCtrlAddrType": cfsDistCtrlAddrType,
       "cfsDistCtrlAddr": cfsDistCtrlAddr,
       "cfsDistCtrlAction": cfsDistCtrlAction,
       "ciscoCFSMIBConformance": ciscoCFSMIBConformance,
       "ciscoCFSMIBCompliances": ciscoCFSMIBCompliances,
       "ciscoCFSMIBCompliance": ciscoCFSMIBCompliance,
       "ciscoCFSMIBComplianceRev1": ciscoCFSMIBComplianceRev1,
       "ciscoCFSMIBComplianceRev2": ciscoCFSMIBComplianceRev2,
       "ciscoCFSMIBComplianceRev3": ciscoCFSMIBComplianceRev3,
       "ciscoCFSMIBGroups": ciscoCFSMIBGroups,
       "cfsFeatureOpGroup": cfsFeatureOpGroup,
       "cfsPendingConfOwnerGroup": cfsPendingConfOwnerGroup,
       "cfsFeatureNotifObjectsGroup": cfsFeatureNotifObjectsGroup,
       "cfsFeatureActionNotifGroup": cfsFeatureActionNotifGroup,
       "cfsMergeFailNotifGroup": cfsMergeFailNotifGroup,
       "cfsMembersGroup": cfsMembersGroup,
       "cfsFeatureOpExtGroup": cfsFeatureOpExtGroup,
       "cfsPeerDiscoveryNotifGroup": cfsPeerDiscoveryNotifGroup,
       "cfsFeatureOpGroupRev1": cfsFeatureOpGroupRev1,
       "cfsDistCtrlGroup": cfsDistCtrlGroup,
       "cfsDistCtrlInetGroup": cfsDistCtrlInetGroup,
       "cfsFeatureOpGroupRev2": cfsFeatureOpGroupRev2,
       "cfsFeatureOpExtGroupRev1": cfsFeatureOpExtGroupRev1}
)
