# SNMP MIB module (CISCO-CBP-TARGET-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CBP-TARGET-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:09:01 2026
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

(CcbptPolicyIdentifier,
 CcbptPolicyIdentifierOrZero,
 CcbptPolicySourceType,
 CcbptTargetDirection,
 CcbptTargetId,
 CcbptTargetType) = mibBuilder.importSymbols(
    "CISCO-CBP-TARGET-TC-MIB",
    "CcbptPolicyIdentifier",
    "CcbptPolicyIdentifierOrZero",
    "CcbptPolicySourceType",
    "CcbptTargetDirection",
    "CcbptTargetId",
    "CcbptTargetType")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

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
 RowPointer,
 RowStatus,
 StorageType,
 TextualConvention,
 TimeStamp) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowPointer",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TimeStamp")


# MODULE-IDENTITY

ciscoCbpTargetMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 533)
)
if mibBuilder.loadTexts:
    ciscoCbpTargetMIB.setRevisions(
        ("2006-05-24 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoCbpTargetMIB.setLastUpdated("200605240000Z")
if mibBuilder.loadTexts:
    ciscoCbpTargetMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoCbpTargetMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134-1706 USA Tel: +1 800 553-NETS E-mail: cs-c3pl@cisco.com, cs-qos@cisco.com")
if mibBuilder.loadTexts:
    ciscoCbpTargetMIB.setDescription("This MIB module defines the managed objects for representing targets which have class-based policy mappings. A target can be any logical interface to which a class-based policy is able to be associated.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoCbpTargetMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoCbpTargetMIBNotifs = _CiscoCbpTargetMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 533, 0)
)
_CiscoCbpTargetMIBObjects_ObjectIdentity = ObjectIdentity
ciscoCbpTargetMIBObjects = _CiscoCbpTargetMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 533, 1)
)
_CcbptTargetAttachCfg_ObjectIdentity = ObjectIdentity
ccbptTargetAttachCfg = _CcbptTargetAttachCfg_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 533, 1, 1)
)
_CcbptPolicyIdNext_Type = CcbptPolicyIdentifierOrZero
_CcbptPolicyIdNext_Object = MibScalar
ccbptPolicyIdNext = _CcbptPolicyIdNext_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 533, 1, 1, 1),
    _CcbptPolicyIdNext_Type()
)
ccbptPolicyIdNext.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccbptPolicyIdNext.setStatus("current")
if mibBuilder.loadTexts:
    ccbptPolicyIdNext.setDescription("This object indicates the next available value of ccbptPolicyId that can be used to create a new conceptual row in the ccbptTargetTable. If no available identifier exists, then this object will have the value '0'. ")
_CcbptTargetTable_Object = MibTable
ccbptTargetTable = _CcbptTargetTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 533, 1, 1, 2)
)
if mibBuilder.loadTexts:
    ccbptTargetTable.setStatus("current")
if mibBuilder.loadTexts:
    ccbptTargetTable.setDescription("This table describes the class-based policy attachments to to specific targets. ")
_CcbptTargetEntry_Object = MibTableRow
ccbptTargetEntry = _CcbptTargetEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 533, 1, 1, 2, 1)
)
ccbptTargetEntry.setIndexNames(
    (0, "CISCO-CBP-TARGET-MIB", "ccbptTargetType"),
    (0, "CISCO-CBP-TARGET-MIB", "ccbptTargetId"),
    (0, "CISCO-CBP-TARGET-MIB", "ccbptTargetDir"),
    (0, "CISCO-CBP-TARGET-MIB", "ccbptPolicySourceType"),
    (0, "CISCO-CBP-TARGET-MIB", "ccbptPolicyId"),
)
if mibBuilder.loadTexts:
    ccbptTargetEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccbptTargetEntry.setDescription("Each entry describes a class-based policy attachment to a particular target. The ccbptTargetType uniquely identifies the type of target in the attachment. Additionally, the ccbptTargetId uniquely identifies the target in attachment and is of the format indicated by the ccbptTargetType. The ccbptTargetDir identifies the direction, relative to the ccbptTargetId, to which the policy is attached. The ccbptPolicySourceType identifies the source-type of the policy attached. The ccbptPolicyId uniquely identifies the policy within the scope of ccbptTargetType, ccbptTargetId, ccbptTargetDir, and ccbptPolicySourceType. A class-based policy attachment to a target can be created through other network management interfaces (e.g., the local console), in which case the SNMP entity will automatically create an entry in this table. A class-based policy attachment to a target can be destroyed through other network management interfaces, in which case the SNMP entity will automatically destroy the corresponding entry in this table. A class-based policy attachment to a target can be created, destroyed, and modified through the SNMP using ccbptTargetStatus using the semantics described by the RowStatus Textual Convention. However, when creating a new class-based policy attachment to a target, the value of ccbptPolicyIdNext should be used to identify the new policy within the scope of the target type, identifier, direction, and policy-source type. ")
_CcbptTargetType_Type = CcbptTargetType
_CcbptTargetType_Object = MibTableColumn
ccbptTargetType = _CcbptTargetType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 533, 1, 1, 2, 1, 1),
    _CcbptTargetType_Type()
)
ccbptTargetType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccbptTargetType.setStatus("current")
if mibBuilder.loadTexts:
    ccbptTargetType.setDescription("The type of target for this class-based policy attachment. This object identifies the format of the ccbptTargetId for this entry. ")
_CcbptTargetId_Type = CcbptTargetId
_CcbptTargetId_Object = MibTableColumn
ccbptTargetId = _CcbptTargetId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 533, 1, 1, 2, 1, 2),
    _CcbptTargetId_Type()
)
ccbptTargetId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccbptTargetId.setStatus("current")
if mibBuilder.loadTexts:
    ccbptTargetId.setDescription("The target identifier for this class-based policy attachment. For decoding the ccbptTargetId refer to the ccbptTargetType object and the CcbptTargetType description. ")
_CcbptTargetDir_Type = CcbptTargetDirection
_CcbptTargetDir_Object = MibTableColumn
ccbptTargetDir = _CcbptTargetDir_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 533, 1, 1, 2, 1, 3),
    _CcbptTargetDir_Type()
)
ccbptTargetDir.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccbptTargetDir.setStatus("current")
if mibBuilder.loadTexts:
    ccbptTargetDir.setDescription("The direction relative to the ccbptTargetId for this class based policy attachment. ")
_CcbptPolicySourceType_Type = CcbptPolicySourceType
_CcbptPolicySourceType_Object = MibTableColumn
ccbptPolicySourceType = _CcbptPolicySourceType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 533, 1, 1, 2, 1, 4),
    _CcbptPolicySourceType_Type()
)
ccbptPolicySourceType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccbptPolicySourceType.setStatus("current")
if mibBuilder.loadTexts:
    ccbptPolicySourceType.setDescription("The source-type of the class-based policy for this target. The source-type refers to the source of the class-based policy definition. The intent of this object is to allow implementations to distinguish between different MIBs defining policy-maps. ")
_CcbptPolicyId_Type = CcbptPolicyIdentifier
_CcbptPolicyId_Object = MibTableColumn
ccbptPolicyId = _CcbptPolicyId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 533, 1, 1, 2, 1, 5),
    _CcbptPolicyId_Type()
)
ccbptPolicyId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccbptPolicyId.setStatus("current")
if mibBuilder.loadTexts:
    ccbptPolicyId.setDescription("Unique identifier of this class-based policy instance. ")
_CcbptTargetStatus_Type = RowStatus
_CcbptTargetStatus_Object = MibTableColumn
ccbptTargetStatus = _CcbptTargetStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 533, 1, 1, 2, 1, 6),
    _CcbptTargetStatus_Type()
)
ccbptTargetStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccbptTargetStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccbptTargetStatus.setDescription("The status of the policy attachment to this target. The value for the corresponding instance of each of the following objects must be valid before the attachment can be activated: -ccbptTargetStorageType -ccbptPolicyMap Observe that no corresponding instance of any object in this table can be modified when the value of this object is 'active'. ")
_CcbptTargetStorageType_Type = StorageType
_CcbptTargetStorageType_Object = MibTableColumn
ccbptTargetStorageType = _CcbptTargetStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 533, 1, 1, 2, 1, 7),
    _CcbptTargetStorageType_Type()
)
ccbptTargetStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccbptTargetStorageType.setStatus("current")
if mibBuilder.loadTexts:
    ccbptTargetStorageType.setDescription("This object indicates how the device stores the data contained by the conceptual row. If an instance of this object has the value 'permanent', then this MIB definition does not require the SNMP entity to allow the instance of any object in the corresponding conceptual row to be writable through the SNMP. ")
_CcbptPolicyMap_Type = RowPointer
_CcbptPolicyMap_Object = MibTableColumn
ccbptPolicyMap = _CcbptPolicyMap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 533, 1, 1, 2, 1, 8),
    _CcbptPolicyMap_Type()
)
ccbptPolicyMap.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccbptPolicyMap.setStatus("current")
if mibBuilder.loadTexts:
    ccbptPolicyMap.setDescription("Refers to the first accessible object in the policy-map definition table used to manage policy-map information for policy-maps for the corresponding ccbptPolicySourceType. Specific MIB tables are not mentioned here as the intent of this mapping is to allow for different implementations to refer to their supported class-based policy definition table without requiring support of a specific MIB module. ")
_CcbptPolicyInstance_Type = RowPointer
_CcbptPolicyInstance_Object = MibTableColumn
ccbptPolicyInstance = _CcbptPolicyInstance_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 533, 1, 1, 2, 1, 9),
    _CcbptPolicyInstance_Type()
)
ccbptPolicyInstance.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccbptPolicyInstance.setStatus("current")
if mibBuilder.loadTexts:
    ccbptPolicyInstance.setDescription("Refers to the first accessible object in the policy instance table used to manage policy instance information for policy-maps of this ccbptPolicySourceType. Specific MIB tables are not mentioned here as the intent of this mapping is to allow for different implementations to refer to their supported class-based policy definition table without requiring support of a specific MIB module. ")
_CcbptPolicyAttachTime_Type = TimeStamp
_CcbptPolicyAttachTime_Object = MibTableColumn
ccbptPolicyAttachTime = _CcbptPolicyAttachTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 533, 1, 1, 2, 1, 10),
    _CcbptPolicyAttachTime_Type()
)
ccbptPolicyAttachTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccbptPolicyAttachTime.setStatus("current")
if mibBuilder.loadTexts:
    ccbptPolicyAttachTime.setDescription("The value of sysUpTime for the last time that the corresponding ccbptTargetStatus instance transitioned to the 'active' state. ")
_CcbptTargetTableLastChange_Type = TimeStamp
_CcbptTargetTableLastChange_Object = MibScalar
ccbptTargetTableLastChange = _CcbptTargetTableLastChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 533, 1, 1, 3),
    _CcbptTargetTableLastChange_Type()
)
ccbptTargetTableLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccbptTargetTableLastChange.setStatus("current")
if mibBuilder.loadTexts:
    ccbptTargetTableLastChange.setDescription("The value of sysUpTime at the time of the last change to an entry in the ccbptTargetTable. ")
_CiscoCbpTargetMIBConform_ObjectIdentity = ObjectIdentity
ciscoCbpTargetMIBConform = _CiscoCbpTargetMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 533, 2)
)
_CiscoCbpTargetMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoCbpTargetMIBCompliances = _CiscoCbpTargetMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 533, 2, 1)
)
_CiscoCbpTargetMIBMIBGroups_ObjectIdentity = ObjectIdentity
ciscoCbpTargetMIBMIBGroups = _CiscoCbpTargetMIBMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 533, 2, 2)
)

# Managed Objects groups

ccbptTargetProvisioningGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 533, 2, 2, 1)
)
ccbptTargetProvisioningGroup.setObjects(
      *(("CISCO-CBP-TARGET-MIB", "ccbptPolicyIdNext"),
        ("CISCO-CBP-TARGET-MIB", "ccbptTargetStatus"),
        ("CISCO-CBP-TARGET-MIB", "ccbptTargetStorageType"),
        ("CISCO-CBP-TARGET-MIB", "ccbptPolicyMap"),
        ("CISCO-CBP-TARGET-MIB", "ccbptPolicyInstance"))
)
if mibBuilder.loadTexts:
    ccbptTargetProvisioningGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccbptTargetProvisioningGroup.setDescription("A collection of managed objects describing the target and class-based policy attachment configuration data. ")

ccbptTargetTimeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 533, 2, 2, 2)
)
ccbptTargetTimeGroup.setObjects(
      *(("CISCO-CBP-TARGET-MIB", "ccbptTargetTableLastChange"),
        ("CISCO-CBP-TARGET-MIB", "ccbptPolicyAttachTime"))
)
if mibBuilder.loadTexts:
    ccbptTargetTimeGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccbptTargetTimeGroup.setDescription("A collection of managed objects describing the target and class-based policy attachment timestamp data. ")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoCbpTargetMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 533, 2, 1, 1)
)
ciscoCbpTargetMIBCompliance.setObjects(
    ("CISCO-CBP-TARGET-MIB", "ccbptTargetProvisioningGroup")
)
if mibBuilder.loadTexts:
    ciscoCbpTargetMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCbpTargetMIBCompliance.setDescription("The compliance statement for SNMP entities that implement the CISCO-CBP-TARGET-MIB. Implementation of this MIB module is strongly recommended for any devices implementing features using class-based policies, such as QoS, NAT, firewall, and MTR (Multi-Topology Routing).")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CBP-TARGET-MIB",
    **{"ciscoCbpTargetMIB": ciscoCbpTargetMIB,
       "ciscoCbpTargetMIBNotifs": ciscoCbpTargetMIBNotifs,
       "ciscoCbpTargetMIBObjects": ciscoCbpTargetMIBObjects,
       "ccbptTargetAttachCfg": ccbptTargetAttachCfg,
       "ccbptPolicyIdNext": ccbptPolicyIdNext,
       "ccbptTargetTable": ccbptTargetTable,
       "ccbptTargetEntry": ccbptTargetEntry,
       "ccbptTargetType": ccbptTargetType,
       "ccbptTargetId": ccbptTargetId,
       "ccbptTargetDir": ccbptTargetDir,
       "ccbptPolicySourceType": ccbptPolicySourceType,
       "ccbptPolicyId": ccbptPolicyId,
       "ccbptTargetStatus": ccbptTargetStatus,
       "ccbptTargetStorageType": ccbptTargetStorageType,
       "ccbptPolicyMap": ccbptPolicyMap,
       "ccbptPolicyInstance": ccbptPolicyInstance,
       "ccbptPolicyAttachTime": ccbptPolicyAttachTime,
       "ccbptTargetTableLastChange": ccbptTargetTableLastChange,
       "ciscoCbpTargetMIBConform": ciscoCbpTargetMIBConform,
       "ciscoCbpTargetMIBCompliances": ciscoCbpTargetMIBCompliances,
       "ciscoCbpTargetMIBCompliance": ciscoCbpTargetMIBCompliance,
       "ciscoCbpTargetMIBMIBGroups": ciscoCbpTargetMIBMIBGroups,
       "ccbptTargetProvisioningGroup": ccbptTargetProvisioningGroup,
       "ccbptTargetTimeGroup": ccbptTargetTimeGroup}
)
