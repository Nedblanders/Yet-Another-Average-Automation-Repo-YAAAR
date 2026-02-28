# SNMP MIB module (CISCO-CALL-RESOURCE-POOL-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CALL-RESOURCE-POOL-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:08:17 2026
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

(CiscoRowOperStatus,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoRowOperStatus")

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
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoCallResourcePoolMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 124)
)
if mibBuilder.loadTexts:
    ciscoCallResourcePoolMIB.setRevisions(
        ("2005-11-18 00:00",
         "1998-11-13 00:00")
    )
if mibBuilder.loadTexts:
    ciscoCallResourcePoolMIB.setLastUpdated("200511180000Z")
if mibBuilder.loadTexts:
    ciscoCallResourcePoolMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoCallResourcePoolMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-resource@cisco.com")
if mibBuilder.loadTexts:
    ciscoCallResourcePoolMIB.setDescription("The MIB module for call resource pool management. This MIB supports the resource pool manager feature of CISCO IOS. This feature provides the ability to accept or reject calls based on DNIS numbers, resources required, user DNS domains, and counts of currently active sessions. ")


# Types definitions


# TEXTUAL-CONVENTIONS



class CcrpPhoneNumber(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )

    if mibBuilder.loadTexts:
        description = "Text string representing a telephone number. Limited to numeric characters 0-9. "


class CcrpPhoneNumberPattern(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )

    if mibBuilder.loadTexts:
        description = "Text string representing a telephone number and wild card characters. Limited to numeric characters 0-9 and the wild cards '.' and 'x'. Both wild card characters match single digits only. "


class PhysicalPosition(TextualConvention, Unsigned32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "A physical port specification. An unsigned integer representing the slot and port within that slot. The value is generated as: slot*10^6 + port Examples: port 16 located in slot 7 would be 7*10^6 + 16 = 7,000,000 + 16 = 7,000,016 port 0 located in slot 0 would be 0*10^6 + 0 = 0 "


# MIB Managed Objects in the order of their OIDs

_CCallResourcePoolMIBObjects_ObjectIdentity = ObjectIdentity
cCallResourcePoolMIBObjects = _CCallResourcePoolMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1)
)
_CcrpConfiguration_ObjectIdentity = ObjectIdentity
ccrpConfiguration = _CcrpConfiguration_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1)
)
_CcrpGeneralConfig_ObjectIdentity = ObjectIdentity
ccrpGeneralConfig = _CcrpGeneralConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 1)
)


class _CcrpNoCPCallTreatment_Type(Integer32):
    """Custom type ccrpNoCPCallTreatment based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("noAnswer", 1),
          ("busy", 2))
    )


_CcrpNoCPCallTreatment_Type.__name__ = "Integer32"
_CcrpNoCPCallTreatment_Object = MibScalar
ccrpNoCPCallTreatment = _CcrpNoCPCallTreatment_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 1, 1),
    _CcrpNoCPCallTreatment_Type()
)
ccrpNoCPCallTreatment.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccrpNoCPCallTreatment.setStatus("current")
if mibBuilder.loadTexts:
    ccrpNoCPCallTreatment.setDescription("Value returned to the telco switch if call is to be rejected because it doesn't match any defined customer profile. noAnswer(1) - ignore the call busy(2) - return busy ")


class _CcrpNoResourceCallTreatment_Type(Integer32):
    """Custom type ccrpNoResourceCallTreatment based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("channelNotAvailable", 1),
          ("busy", 2))
    )


_CcrpNoResourceCallTreatment_Type.__name__ = "Integer32"
_CcrpNoResourceCallTreatment_Object = MibScalar
ccrpNoResourceCallTreatment = _CcrpNoResourceCallTreatment_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 1, 2),
    _CcrpNoResourceCallTreatment_Type()
)
ccrpNoResourceCallTreatment.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccrpNoResourceCallTreatment.setStatus("current")
if mibBuilder.loadTexts:
    ccrpNoResourceCallTreatment.setDescription("Value returned to the telco switch if call is to be rejected because there is no available resource to answer the call. channelNotAvailable(1) - return channel not available, allowing switch to continue searching for an available channel busy(2) - return busy ")
_CcrpDnisConfig_ObjectIdentity = ObjectIdentity
ccrpDnisConfig = _CcrpDnisConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 2)
)
_CcrpDnisGroupTable_Object = MibTable
ccrpDnisGroupTable = _CcrpDnisGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 2, 1)
)
if mibBuilder.loadTexts:
    ccrpDnisGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    ccrpDnisGroupTable.setDescription(" Table of DNIS groups. Each group is a list of individual DNIS numbers. ")
_CcrpDnisGroupEntry_Object = MibTableRow
ccrpDnisGroupEntry = _CcrpDnisGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 2, 1, 1)
)
ccrpDnisGroupEntry.setIndexNames(
    (0, "CISCO-CALL-RESOURCE-POOL-MIB", "ccrpDnisGroupName"),
    (1, "CISCO-CALL-RESOURCE-POOL-MIB", "ccrpDnisGroupMember"),
)
if mibBuilder.loadTexts:
    ccrpDnisGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccrpDnisGroupEntry.setDescription("An entry in the table, containing a single DNIS number for the DNIS group identified by the first index. A single DNIS number may not exist in more than one DNIS group. Entries in this table may be created and deleted via the ccrpDnisGroupRowStatus object or the management console on the system. Using SNMP, rows are created by a SET request setting the value of ccrpDnisGroupRowStatus to 'createAndGo' or 'createAndWait'. Rows are deleted by a SET request setting the value of ccrpDnisGroupRowStatus to 'destroy'. Deleting the last entry for a specific value of ccrpDnisGroupName from this table will cause associated entries in the dependent tables to transition to a 'missingDependency' CiscoRowOperStatus. ")


class _CcrpDnisGroupName_Type(SnmpAdminString):
    """Custom type ccrpDnisGroupName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 23),
    )


_CcrpDnisGroupName_Type.__name__ = "SnmpAdminString"
_CcrpDnisGroupName_Object = MibTableColumn
ccrpDnisGroupName = _CcrpDnisGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 2, 1, 1, 1),
    _CcrpDnisGroupName_Type()
)
ccrpDnisGroupName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccrpDnisGroupName.setStatus("current")
if mibBuilder.loadTexts:
    ccrpDnisGroupName.setDescription("Name for this DNIS group")


class _CcrpDnisGroupMember_Type(CcrpPhoneNumberPattern):
    """Custom type ccrpDnisGroupMember based on CcrpPhoneNumberPattern"""
    subtypeSpec = CcrpPhoneNumberPattern.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CcrpDnisGroupMember_Type.__name__ = "CcrpPhoneNumberPattern"
_CcrpDnisGroupMember_Object = MibTableColumn
ccrpDnisGroupMember = _CcrpDnisGroupMember_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 2, 1, 1, 2),
    _CcrpDnisGroupMember_Type()
)
ccrpDnisGroupMember.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccrpDnisGroupMember.setStatus("current")
if mibBuilder.loadTexts:
    ccrpDnisGroupMember.setDescription("DNIS for member of this DNIS group. A single DNIS number may not be a member of more than one DNIS group. Creating a new entry using a DNIS number that already exists will fail. The existing entry must be removed first, before creating a new entry under a different DNIS group name. ")
_CcrpDnisGroupRowStatus_Type = RowStatus
_CcrpDnisGroupRowStatus_Object = MibTableColumn
ccrpDnisGroupRowStatus = _CcrpDnisGroupRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 2, 1, 1, 3),
    _CcrpDnisGroupRowStatus_Type()
)
ccrpDnisGroupRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccrpDnisGroupRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccrpDnisGroupRowStatus.setDescription("The status of this conceptual row. An entry may not exist in the active(1) state unless all objects in the entry have an appropriate value. All values of RowStatus are allowed. ")
_CcrpDnisGroupCallTypeTable_Object = MibTable
ccrpDnisGroupCallTypeTable = _CcrpDnisGroupCallTypeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 2, 2)
)
if mibBuilder.loadTexts:
    ccrpDnisGroupCallTypeTable.setStatus("current")
if mibBuilder.loadTexts:
    ccrpDnisGroupCallTypeTable.setDescription(" This table is used specify a call type to calls arriving with a signaling protocol which does not provide bearer capability. An example is Channel Associated Signaling (CAS). A call arriving with a DNIS configured in a DNIS group in this table will be assigned the call type given here. ")
_CcrpDnisGroupCallTypeEntry_Object = MibTableRow
ccrpDnisGroupCallTypeEntry = _CcrpDnisGroupCallTypeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 2, 2, 1)
)
ccrpDnisGroupCallTypeEntry.setIndexNames(
    (1, "CISCO-CALL-RESOURCE-POOL-MIB", "ccrpDnisGroupName"),
)
if mibBuilder.loadTexts:
    ccrpDnisGroupCallTypeEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccrpDnisGroupCallTypeEntry.setDescription("An entry in the table, identifying a call type to assign to calls within the DNIS group. Entries in this table may be created and deleted via the ccrpDnisGroupCallTypeRowStatus object or the management console on the system. Using SNMP, rows are created by a SET request setting the value of ccrpDnisGroupCallTypeRowStatus to 'createAndGo' or 'createAndWait'. Rows are deleted by a SET request setting the value of ccrpDnisGroupRowStatus to 'destroy'. Creating a new row with a value of ccrpDnisGroupName which does not yet exist in ccrpDnisGroupTable will cause the new row's ccrpDnisGroupCallTypeOperStatus to have the value 'missingDependency'. Existing rows may be modified when the row is active. ")


class _CcrpDnisGroupCallType_Type(Integer32):
    """Custom type ccrpDnisGroupCallType based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("digital", 1),
          ("speech", 2),
          ("undefined", 3))
    )


_CcrpDnisGroupCallType_Type.__name__ = "Integer32"
_CcrpDnisGroupCallType_Object = MibTableColumn
ccrpDnisGroupCallType = _CcrpDnisGroupCallType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 2, 2, 1, 1),
    _CcrpDnisGroupCallType_Type()
)
ccrpDnisGroupCallType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccrpDnisGroupCallType.setStatus("current")
if mibBuilder.loadTexts:
    ccrpDnisGroupCallType.setDescription("Call type to assign to calls arriving with DNIS number in this entry's DNIS group. ")
_CcrpDnisGroupCallTypeOperStatus_Type = CiscoRowOperStatus
_CcrpDnisGroupCallTypeOperStatus_Object = MibTableColumn
ccrpDnisGroupCallTypeOperStatus = _CcrpDnisGroupCallTypeOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 2, 2, 1, 2),
    _CcrpDnisGroupCallTypeOperStatus_Type()
)
ccrpDnisGroupCallTypeOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccrpDnisGroupCallTypeOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccrpDnisGroupCallTypeOperStatus.setDescription("A control object to indicate the operational status of this entry. This object is used to determine that the dependencies for this entry are valid and active. This entry is dependent on entries in ccrpDnisGroupTable. ")
_CcrpDnisGroupCallTypeRowStatus_Type = RowStatus
_CcrpDnisGroupCallTypeRowStatus_Object = MibTableColumn
ccrpDnisGroupCallTypeRowStatus = _CcrpDnisGroupCallTypeRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 2, 2, 1, 3),
    _CcrpDnisGroupCallTypeRowStatus_Type()
)
ccrpDnisGroupCallTypeRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccrpDnisGroupCallTypeRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccrpDnisGroupCallTypeRowStatus.setDescription("The status of this conceptual row. An entry may not exist in the active(1) state unless all objects in the entry have an appropriate value. All values of RowStatus are allowed. ")
_CcrpCallDiscriminatorConfig_ObjectIdentity = ObjectIdentity
ccrpCallDiscriminatorConfig = _CcrpCallDiscriminatorConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 3)
)
_CcrpCallDiscriminatorTable_Object = MibTable
ccrpCallDiscriminatorTable = _CcrpCallDiscriminatorTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 3, 1)
)
if mibBuilder.loadTexts:
    ccrpCallDiscriminatorTable.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCallDiscriminatorTable.setDescription("Table of call discriminator definitions. A call discriminator enables call filtering based on call DNIS and call type. Calls to a specific DNIS which have call types identified in the associated call discriminator definition will be rejected. ")
_CcrpCallDiscriminatorEntry_Object = MibTableRow
ccrpCallDiscriminatorEntry = _CcrpCallDiscriminatorEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 3, 1, 1)
)
ccrpCallDiscriminatorEntry.setIndexNames(
    (1, "CISCO-CALL-RESOURCE-POOL-MIB", "ccrpCDName"),
)
if mibBuilder.loadTexts:
    ccrpCallDiscriminatorEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCallDiscriminatorEntry.setDescription("An entry in the table, containing information about a single call discriminator definition. Entries in this table may be created and deleted via the ccrpCDRowStatus object or the management console on the system. Using SNMP, rows are created by a SET request setting the value of ccrpCDRowStatus to 'createAndGo' or 'createAndWait'. Rows are deleted by a SET request setting the value of ccrpCDRowStatus to 'destroy'. Deleting an entry from this table will cause associated entries in dependent tables to transition to a 'missingDependency' CiscoRowOperStatus. Existing rows may be modified when the row is active. ")


class _CcrpCDName_Type(SnmpAdminString):
    """Custom type ccrpCDName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 23),
    )


_CcrpCDName_Type.__name__ = "SnmpAdminString"
_CcrpCDName_Object = MibTableColumn
ccrpCDName = _CcrpCDName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 3, 1, 1, 1),
    _CcrpCDName_Type()
)
ccrpCDName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccrpCDName.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCDName.setDescription("Name for this call discriminator definition")


class _CcrpCDCallType_Type(Bits):
    """Custom type ccrpCDCallType based on Bits"""
    defaultBinValue = "0"

    namedValues = NamedValues(
        *(("digital", 0),
          ("speech", 1),
          ("v110", 2),
          ("v120", 3))
    )

_CcrpCDCallType_Type.__name__ = "Bits"
_CcrpCDCallType_Object = MibTableColumn
ccrpCDCallType = _CcrpCDCallType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 3, 1, 1, 2),
    _CcrpCDCallType_Type()
)
ccrpCDCallType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccrpCDCallType.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCDCallType.setDescription("Indicates types of calls to be filtered by this call discriminator definition. This object is a bit map, with each bit representing a different call type as identified below. A 1-bit indicates that call type is filtered. A 0-bit indicates that call type is not filtered. Bit 0 - Digital Bit 1 - Speech Bit 2 - V.110 Bit 3 - V.120 Setting all defined bits to 1 would result in all calls being rejected by this call discriminator. Setting all defined bits to zero would result in all calls being accepted by this discriminator. ")
_CcrpCDRowStatus_Type = RowStatus
_CcrpCDRowStatus_Object = MibTableColumn
ccrpCDRowStatus = _CcrpCDRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 3, 1, 1, 3),
    _CcrpCDRowStatus_Type()
)
ccrpCDRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccrpCDRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCDRowStatus.setDescription("The status of this conceptual row. An entry may not exist in the active(1) state unless all objects in the entry have an appropriate value. All values of RowStatus are allowed. ")
_CcrpCDDiscriminatedGrpTable_Object = MibTable
ccrpCDDiscriminatedGrpTable = _CcrpCDDiscriminatedGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 3, 2)
)
if mibBuilder.loadTexts:
    ccrpCDDiscriminatedGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCDDiscriminatedGrpTable.setDescription(" Table identifying the groups to which each call discriminator definition is applied. ")
_CcrpCDDiscriminatedGrpEntry_Object = MibTableRow
ccrpCDDiscriminatedGrpEntry = _CcrpCDDiscriminatedGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 3, 2, 1)
)
ccrpCDDiscriminatedGrpEntry.setIndexNames(
    (0, "CISCO-CALL-RESOURCE-POOL-MIB", "ccrpCDName"),
    (0, "CISCO-CALL-RESOURCE-POOL-MIB", "ccrpCDDiscriminatedGroupName"),
    (0, "CISCO-CALL-RESOURCE-POOL-MIB", "ccrpCDDiscriminatedGroupType"),
)
if mibBuilder.loadTexts:
    ccrpCDDiscriminatedGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCDDiscriminatedGrpEntry.setDescription("Each entry identifies a group to be discriminated by the call discriminator. There may be multiple entries for the same call discriminator name. The same [group name, group type] pair may appear under multiple call discriminators. Entries in this table may be created and deleted via the ccrpCDDiscriminatedGroupRowStatus object or the management console on the system. Using SNMP, rows are created by a SET request setting the value of ccrpCDDnisGroupRowStatus to 'createAndGo' or 'createAndWait'. Rows are deleted by a SET request setting the value of ccrpCDDnisGroupRowStatus to 'destroy'. Creating a new row with a value of ccrpCDName which does not yet exist in ccrpCallDiscriminatorTable will cause the new row's ccrpCDDiscriminatedGroupOperStatus to have the value 'missingDependency'. ")


class _CcrpCDDiscriminatedGroupName_Type(SnmpAdminString):
    """Custom type ccrpCDDiscriminatedGroupName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 23),
    )


_CcrpCDDiscriminatedGroupName_Type.__name__ = "SnmpAdminString"
_CcrpCDDiscriminatedGroupName_Object = MibTableColumn
ccrpCDDiscriminatedGroupName = _CcrpCDDiscriminatedGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 3, 2, 1, 1),
    _CcrpCDDiscriminatedGroupName_Type()
)
ccrpCDDiscriminatedGroupName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccrpCDDiscriminatedGroupName.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCDDiscriminatedGroupName.setDescription("Name for the group being discriminated If this is a DNIS group, the value of this object is the same as some value of ccrmDnisGroupName. ")


class _CcrpCDDiscriminatedGroupType_Type(Integer32):
    """Custom type ccrpCDDiscriminatedGroupType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            1
        )
    )
    namedValues = NamedValues(
        ("dnis", 1)
    )


_CcrpCDDiscriminatedGroupType_Type.__name__ = "Integer32"
_CcrpCDDiscriminatedGroupType_Object = MibTableColumn
ccrpCDDiscriminatedGroupType = _CcrpCDDiscriminatedGroupType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 3, 2, 1, 2),
    _CcrpCDDiscriminatedGroupType_Type()
)
ccrpCDDiscriminatedGroupType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccrpCDDiscriminatedGroupType.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCDDiscriminatedGroupType.setDescription("Indicates type of group being discriminated and the table where the value of ccrpCDDiscriminatedGroupName is defined. dnis(1) - DNIS Group. Value in ccrpCDDiscriminatedGroupName is same as value of ccrpDnisGroupName in the ccrpDnisGroupTable. ")
_CcrpCDDiscriminatedGroupOperStatus_Type = CiscoRowOperStatus
_CcrpCDDiscriminatedGroupOperStatus_Object = MibTableColumn
ccrpCDDiscriminatedGroupOperStatus = _CcrpCDDiscriminatedGroupOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 3, 2, 1, 3),
    _CcrpCDDiscriminatedGroupOperStatus_Type()
)
ccrpCDDiscriminatedGroupOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccrpCDDiscriminatedGroupOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCDDiscriminatedGroupOperStatus.setDescription("A control object to indicate the operational status of this entry. This object is used to determine that the dependencies for this entry are valid and active. This entry is currently only dependent on entries in ccrpDnisGroupTable. ")
_CcrpCDDiscriminatedGroupRowStatus_Type = RowStatus
_CcrpCDDiscriminatedGroupRowStatus_Object = MibTableColumn
ccrpCDDiscriminatedGroupRowStatus = _CcrpCDDiscriminatedGroupRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 3, 2, 1, 4),
    _CcrpCDDiscriminatedGroupRowStatus_Type()
)
ccrpCDDiscriminatedGroupRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccrpCDDiscriminatedGroupRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCDDiscriminatedGroupRowStatus.setDescription("The status of this conceptual row. An entry may not exist in the active(1) state unless associated entries in other tables are also active. All values of RowStatus are allowed. ")
_CcrpResourceConfig_ObjectIdentity = ObjectIdentity
ccrpResourceConfig = _CcrpResourceConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 4)
)
_CcrpResourceTable_Object = MibTable
ccrpResourceTable = _CcrpResourceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 4, 1)
)
if mibBuilder.loadTexts:
    ccrpResourceTable.setStatus("current")
if mibBuilder.loadTexts:
    ccrpResourceTable.setDescription(" Table of resource group definitions. Resources within a group have identical capabilities. Group membership or size is defined differently depending on the nature of the resource. Resources identified by physical locality (port-based) are specified with multiple ranges in the ccrpResourceRangeTable. Alternatively, groups consisting of non-port resources simply use a single limit to specify the size. The object ccrpResourcePortBased is used to indicate the resource type. ")
_CcrpResourceEntry_Object = MibTableRow
ccrpResourceEntry = _CcrpResourceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 4, 1, 1)
)
ccrpResourceEntry.setIndexNames(
    (1, "CISCO-CALL-RESOURCE-POOL-MIB", "ccrpResourceName"),
)
if mibBuilder.loadTexts:
    ccrpResourceEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccrpResourceEntry.setDescription(" An entry in the table, containing definition for a single resource group. Entries in this table may be created and deleted via the ccrpResourceGroupRowStatus object or the management console on the system. Using SNMP, rows are created by a SET request setting the value of ccrpResourceGroupRowStatus to 'createAndGo' or 'createAndWait'. Rows are deleted by a SET request setting the value of ccrpResourceGroupRowStatus to 'destroy'. Deleting an entry from this table will cause associated entries in dependent tables to transition to a 'missingDependency' CiscoRowOperStatus. Existing rows may be modified when the row is active. ")


class _CcrpResourceName_Type(SnmpAdminString):
    """Custom type ccrpResourceName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 23),
    )


_CcrpResourceName_Type.__name__ = "SnmpAdminString"
_CcrpResourceName_Object = MibTableColumn
ccrpResourceName = _CcrpResourceName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 4, 1, 1, 1),
    _CcrpResourceName_Type()
)
ccrpResourceName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccrpResourceName.setStatus("current")
if mibBuilder.loadTexts:
    ccrpResourceName.setDescription("Name for this physical resource")


class _CcrpResourcePortBased_Type(TruthValue):
    """Custom type ccrpResourcePortBased based on TruthValue"""
    defaultValue = 1


_CcrpResourcePortBased_Type.__name__ = "TruthValue"
_CcrpResourcePortBased_Object = MibTableColumn
ccrpResourcePortBased = _CcrpResourcePortBased_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 4, 1, 1, 2),
    _CcrpResourcePortBased_Type()
)
ccrpResourcePortBased.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccrpResourcePortBased.setStatus("current")
if mibBuilder.loadTexts:
    ccrpResourcePortBased.setDescription("Indicates if the resources within this group are are port-based or not. Instantiating this with a value of false will also instantiate ccrpResourceLimit. ")


class _CcrpResourceLimit_Type(Unsigned32):
    """Custom type ccrpResourceLimit based on Unsigned32"""
    defaultValue = 0


_CcrpResourceLimit_Type.__name__ = "Unsigned32"
_CcrpResourceLimit_Object = MibTableColumn
ccrpResourceLimit = _CcrpResourceLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 4, 1, 1, 3),
    _CcrpResourceLimit_Type()
)
ccrpResourceLimit.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccrpResourceLimit.setStatus("current")
if mibBuilder.loadTexts:
    ccrpResourceLimit.setDescription("Specifies the size of this resource group for non-port based resources. This object is not instantiated for port-based resources. ")
_CcrpResourceGroupOperStatus_Type = CiscoRowOperStatus
_CcrpResourceGroupOperStatus_Object = MibTableColumn
ccrpResourceGroupOperStatus = _CcrpResourceGroupOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 4, 1, 1, 4),
    _CcrpResourceGroupOperStatus_Type()
)
ccrpResourceGroupOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccrpResourceGroupOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccrpResourceGroupOperStatus.setDescription("A control object to indicate the operational status of this entry. This object is used to determine that the dependencies for this entry are valid and active. This entry is dependent on entries in ccrpResourceRangeTable if the value of ccrpResourcePortBased is true. ")
_CcrpResourceGroupRowStatus_Type = RowStatus
_CcrpResourceGroupRowStatus_Object = MibTableColumn
ccrpResourceGroupRowStatus = _CcrpResourceGroupRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 4, 1, 1, 5),
    _CcrpResourceGroupRowStatus_Type()
)
ccrpResourceGroupRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccrpResourceGroupRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccrpResourceGroupRowStatus.setDescription("The status of this conceptual row. An entry may not exist in the active(1) state unless all objects in the entry have an appropriate value. All values of RowStatus are allowed. ")
_CcrpResourceRangeTable_Object = MibTable
ccrpResourceRangeTable = _CcrpResourceRangeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 4, 2)
)
if mibBuilder.loadTexts:
    ccrpResourceRangeTable.setStatus("current")
if mibBuilder.loadTexts:
    ccrpResourceRangeTable.setDescription(" Table of physical resource range definitions. Resources within a group have identical capabilities. The hardware implementing the resources within a range must be of the same type. Multiple ranges may be associated with the same resource group. Each range within a single resource group must be of identical hardware type. A resource range may not be associated with multiple resource groups. ")
_CcrpResourceRangeEntry_Object = MibTableRow
ccrpResourceRangeEntry = _CcrpResourceRangeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 4, 2, 1)
)
ccrpResourceRangeEntry.setIndexNames(
    (0, "CISCO-CALL-RESOURCE-POOL-MIB", "ccrpResourceName"),
    (0, "CISCO-CALL-RESOURCE-POOL-MIB", "ccrpResourceRangeIndex"),
)
if mibBuilder.loadTexts:
    ccrpResourceRangeEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccrpResourceRangeEntry.setDescription(" An entry in the table, containing definition for a single physical resource range. Each entry specifies a contiguous range of individual resources using start and end identification. The individual resources within a range must be of the same type and capabilities. Entries in this table may be created and deleted via the ccrpResourceRangeRangeRowStatus object or the management console on the system. Using SNMP, rows are created by a SET request setting the value of ccrpResourceRangeRowStatus to 'createAndGo' or 'createAndWait'. Rows are deleted by a SET request setting the value of ccrpResourceRangeRowStatus to 'destroy'. Deleting the last entry for a specific value of ccrpResourceName from this table will cause the associated entry in the dependent ccrpResourceTable to transition to a 'missingDependency' CiscoRowOperStatus. Existing rows may be modified when the row is active. ")


class _CcrpResourceRangeIndex_Type(Unsigned32):
    """Custom type ccrpResourceRangeIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CcrpResourceRangeIndex_Type.__name__ = "Unsigned32"
_CcrpResourceRangeIndex_Object = MibTableColumn
ccrpResourceRangeIndex = _CcrpResourceRangeIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 4, 2, 1, 1),
    _CcrpResourceRangeIndex_Type()
)
ccrpResourceRangeIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccrpResourceRangeIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccrpResourceRangeIndex.setDescription("Index for this physical resource range within the resource group. ")


class _CcrpResourceRangeStartPort_Type(PhysicalPosition):
    """Custom type ccrpResourceRangeStartPort based on PhysicalPosition"""
    defaultValue = 0


_CcrpResourceRangeStartPort_Type.__name__ = "PhysicalPosition"
_CcrpResourceRangeStartPort_Object = MibTableColumn
ccrpResourceRangeStartPort = _CcrpResourceRangeStartPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 4, 2, 1, 2),
    _CcrpResourceRangeStartPort_Type()
)
ccrpResourceRangeStartPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccrpResourceRangeStartPort.setStatus("current")
if mibBuilder.loadTexts:
    ccrpResourceRangeStartPort.setDescription(" Range start for specifying resources within this range. The allowable values for each field within this object is system specific. The default value is slot 0, port 0 ")


class _CcrpResourceRangeEndPort_Type(PhysicalPosition):
    """Custom type ccrpResourceRangeEndPort based on PhysicalPosition"""
    defaultValue = 0


_CcrpResourceRangeEndPort_Type.__name__ = "PhysicalPosition"
_CcrpResourceRangeEndPort_Object = MibTableColumn
ccrpResourceRangeEndPort = _CcrpResourceRangeEndPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 4, 2, 1, 3),
    _CcrpResourceRangeEndPort_Type()
)
ccrpResourceRangeEndPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccrpResourceRangeEndPort.setStatus("current")
if mibBuilder.loadTexts:
    ccrpResourceRangeEndPort.setDescription(" Range end for specifying resources within this range. The allowable values for each field within this object is system specific. The default value is slot 0, port 0 ")
_CcrpResourceRangeOperStatus_Type = CiscoRowOperStatus
_CcrpResourceRangeOperStatus_Object = MibTableColumn
ccrpResourceRangeOperStatus = _CcrpResourceRangeOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 4, 2, 1, 4),
    _CcrpResourceRangeOperStatus_Type()
)
ccrpResourceRangeOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccrpResourceRangeOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccrpResourceRangeOperStatus.setDescription("A control object to indicate the operational status of this entry. This object is used to determine that the dependencies for this entry are valid and active. This entry is dependent on entries in ccrpResourceGroupTable. ")
_CcrpResourceRangeRowStatus_Type = RowStatus
_CcrpResourceRangeRowStatus_Object = MibTableColumn
ccrpResourceRangeRowStatus = _CcrpResourceRangeRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 4, 2, 1, 5),
    _CcrpResourceRangeRowStatus_Type()
)
ccrpResourceRangeRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccrpResourceRangeRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccrpResourceRangeRowStatus.setDescription("The status of this conceptual row. An entry may not exist in the active(1) state unless all objects in the entry have an appropriate value. All values of RowStatus are allowed. ")
_CcrpCustomerProfileConfig_ObjectIdentity = ObjectIdentity
ccrpCustomerProfileConfig = _CcrpCustomerProfileConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 5)
)
_CcrpCustomerProfileTable_Object = MibTable
ccrpCustomerProfileTable = _CcrpCustomerProfileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 5, 1)
)
if mibBuilder.loadTexts:
    ccrpCustomerProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCustomerProfileTable.setDescription("Table of customer profiles definitions. ")
_CcrpCustomerProfileEntry_Object = MibTableRow
ccrpCustomerProfileEntry = _CcrpCustomerProfileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 5, 1, 1)
)
ccrpCustomerProfileEntry.setIndexNames(
    (1, "CISCO-CALL-RESOURCE-POOL-MIB", "ccrpCPName"),
)
if mibBuilder.loadTexts:
    ccrpCustomerProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCustomerProfileEntry.setDescription("An entry in the table, containing information about a single customer profile. Entries in this table may be created and deleted via the ccrpCPRowStatus object or the management console on the system. Using SNMP, rows are created by a SET request setting the value of ccrpCPRowStatus to 'createAndGo' or 'createAndWait'. Rows are deleted by a SET request setting the value of ccrpCPRowStatus to 'destroy'. Deleting an entry from this table will cause associated entries in dependent tables to transition to a 'missingDependency' CiscoRowOperStatus. Existing rows may be modified when the row is active. ")


class _CcrpCPName_Type(SnmpAdminString):
    """Custom type ccrpCPName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 23),
    )


_CcrpCPName_Type.__name__ = "SnmpAdminString"
_CcrpCPName_Object = MibTableColumn
ccrpCPName = _CcrpCPName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 5, 1, 1, 1),
    _CcrpCPName_Type()
)
ccrpCPName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccrpCPName.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCPName.setDescription("Name for this Customer Profile")


class _CcrpCPSessionLimit_Type(Unsigned32):
    """Custom type ccrpCPSessionLimit based on Unsigned32"""
    defaultValue = 0


_CcrpCPSessionLimit_Type.__name__ = "Unsigned32"
_CcrpCPSessionLimit_Object = MibTableColumn
ccrpCPSessionLimit = _CcrpCPSessionLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 5, 1, 1, 2),
    _CcrpCPSessionLimit_Type()
)
ccrpCPSessionLimit.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccrpCPSessionLimit.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCPSessionLimit.setDescription("Simultaneous sessions limit for this customer profile. This is a soft limit if overflow is allowed as indicated in the object ccrpCPOverflow. The allowable value range is platform specific. ")


class _CcrpCPOverflow_Type(Integer32):
    """Custom type ccrpCPOverflow based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 2147483647),
    )


_CcrpCPOverflow_Type.__name__ = "Integer32"
_CcrpCPOverflow_Object = MibTableColumn
ccrpCPOverflow = _CcrpCPOverflow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 5, 1, 1, 3),
    _CcrpCPOverflow_Type()
)
ccrpCPOverflow.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccrpCPOverflow.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCPOverflow.setDescription("Number of simultaneous sessions allowed over the value specified in ccrpCPSessionLimit. If this value is zero, no overflow is allowed and ccrpCPSessionLimit is a hard limit. If this value is -1, the is no overflow limit. All calls will be accepted, up to the exhaustion of system resources. The allowable value range is platform specific. ")
_CcrpCPRowStatus_Type = RowStatus
_CcrpCPRowStatus_Object = MibTableColumn
ccrpCPRowStatus = _CcrpCPRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 5, 1, 1, 4),
    _CcrpCPRowStatus_Type()
)
ccrpCPRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccrpCPRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCPRowStatus.setDescription("The status of this conceptual row. An entry may not exist in the active(1) state unless all objects in the entry have an appropriate value. All values of RowStatus are allowed. ")
_CcrpCPDnisGrpTable_Object = MibTable
ccrpCPDnisGrpTable = _CcrpCPDnisGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 5, 2)
)
if mibBuilder.loadTexts:
    ccrpCPDnisGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCPDnisGrpTable.setDescription("Table identifying DNIS groups for each customer profile ")
_CcrpCPDnisGrpEntry_Object = MibTableRow
ccrpCPDnisGrpEntry = _CcrpCPDnisGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 5, 2, 1)
)
ccrpCPDnisGrpEntry.setIndexNames(
    (0, "CISCO-CALL-RESOURCE-POOL-MIB", "ccrpCPName"),
    (1, "CISCO-CALL-RESOURCE-POOL-MIB", "ccrpDnisGroupName"),
)
if mibBuilder.loadTexts:
    ccrpCPDnisGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCPDnisGrpEntry.setDescription("Each entry identifying a DNIS group for customer profile. There may be multiple entries for the same customer profile name. A single DNIS group may not be associated with more than one customer profile. Entries in this table may be created and deleted via the ccrpCPDnisGroupRowStatus object or the management console on the system. Using SNMP, rows are created by a SET request setting the value of ccrpCPDnisGroupRowStatus to 'createAndGo' or 'createAndWait'. Rows are deleted by a SET request setting the value of ccrpCPDnisGroupRowStatus to 'destroy'. Creating a new row with values of ccrpCPName or ccrpDnisGroupName which do not yet exist in ccrpCustomerProfileTable or ccrpDnisGroupTable respectively will cause the new row's ccrpCPDnisGroupOperStatus to have the value 'missingDependency'. Existing rows may be modified when the row is active. ")
_CcrpCPDnisGroupOperStatus_Type = CiscoRowOperStatus
_CcrpCPDnisGroupOperStatus_Object = MibTableColumn
ccrpCPDnisGroupOperStatus = _CcrpCPDnisGroupOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 5, 2, 1, 1),
    _CcrpCPDnisGroupOperStatus_Type()
)
ccrpCPDnisGroupOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccrpCPDnisGroupOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCPDnisGroupOperStatus.setDescription("A control object to indicate the operational status of this entry. This object is used to determine that the dependencies for this entry are valid and active. This entry is dependent on entries in ccrpDnisGroupTable and ccrpCustomerProfileTable. ")
_CcrpCPDnisGroupRowStatus_Type = RowStatus
_CcrpCPDnisGroupRowStatus_Object = MibTableColumn
ccrpCPDnisGroupRowStatus = _CcrpCPDnisGroupRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 5, 2, 1, 2),
    _CcrpCPDnisGroupRowStatus_Type()
)
ccrpCPDnisGroupRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccrpCPDnisGroupRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCPDnisGroupRowStatus.setDescription("The status of this conceptual row. An entry may not exist in the active(1) state unless all objects in the entry have an appropriate value. All values of RowStatus are allowed. ")
_CcrpCPResourceGrpTable_Object = MibTable
ccrpCPResourceGrpTable = _CcrpCPResourceGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 5, 3)
)
if mibBuilder.loadTexts:
    ccrpCPResourceGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCPResourceGrpTable.setDescription(" Table identifying resources groups for each customer profile. ")
_CcrpCPResourceGrpEntry_Object = MibTableRow
ccrpCPResourceGrpEntry = _CcrpCPResourceGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 5, 3, 1)
)
ccrpCPResourceGrpEntry.setIndexNames(
    (0, "CISCO-CALL-RESOURCE-POOL-MIB", "ccrpCPName"),
    (0, "CISCO-CALL-RESOURCE-POOL-MIB", "ccrpResourceName"),
    (0, "CISCO-CALL-RESOURCE-POOL-MIB", "ccrpCPResourceCallType"),
)
if mibBuilder.loadTexts:
    ccrpCPResourceGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCPResourceGrpEntry.setDescription(" Each entry identifying a resource group for a customer profile. There may be multiple resource group entries for the same customer profile name. A single resource group may be associated with more than one customer profile. Entries in this table may be created and deleted via the ccrpCPResourceRowStatus object or the management console on the system. Using SNMP, rows are created by a SET request setting the value of ccrpCPResourceRowStatus to 'createAndGo' or 'createAndWait'. Rows are deleted by a SET request setting the value of ccrpCPResourceRowStatus to 'destroy'. Creating a new row with values of ccrpCPName or ccrpResourceName which do not yet exist in ccrpCustomerProfileTable or ccrpResourceTable respectively will cause the new row's ccrpCPDnisGroupOperStatus to have the value 'missingDependency'. Existing rows may be modified when the row is active. ")


class _CcrpCPResourceCallType_Type(Bits):
    """Custom type ccrpCPResourceCallType based on Bits"""
    namedValues = NamedValues(
        *(("digital", 0),
          ("speech", 1),
          ("v110", 2),
          ("v120", 3))
    )

_CcrpCPResourceCallType_Type.__name__ = "Bits"
_CcrpCPResourceCallType_Object = MibTableColumn
ccrpCPResourceCallType = _CcrpCPResourceCallType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 5, 3, 1, 1),
    _CcrpCPResourceCallType_Type()
)
ccrpCPResourceCallType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccrpCPResourceCallType.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCPResourceCallType.setDescription("Indicates types of calls to assign to this resource for this customer profile. This object is a bit map, with each bit representing a different call type as identified below. A 1-bit indicates that call type is supported. A 0-bit indicates that call type is not supported. Bit 0 - Digital Bit 1 - Speech Bit 2 - V.110 Bit 3 - V.120 Setting all defined bits to 1 would result in this resource being available for all calls. Setting all defined bits to zero would result no calls being assigned to this resource. Q.931 specifies Bearer Capability associated with calls. RFC 2127, ISDN MIB defines the object isdnBearInfoType, combining Q.931 bearer capability information transfer capability and user rate. The correlation between Q.931 information transfer capability and call types is: Call Type Q.931 --------- ----- digital = {unrestricted digital, restricted digital} speech = {speech, 3.1kHz audio, 7kHz audio} v110 = {Anything with V.110 User Info Layer} v120 = {Anything with V.120 User Info Layer} The Q.931 user info layer values of V.110 or V.120 override all other fields in determining resource manager call types. The remaining Q.931 transfer capabilities are not currently supported by resource manager. The mapping for RFC2127 is: Call Type RFC2127 --------- ------- digital = {unrestrictedDigital,unrestrictedDigital56, restrictedDigital} speech = {speech, audio31, audio7} v110 = {Not represented in RFC2127} v120 = {Not represented in RFC2127} The remaining RFC2127 values are not currently supported by resource manager. ")


class _CcrpCPResourceServiceProfileName_Type(SnmpAdminString):
    """Custom type ccrpCPResourceServiceProfileName based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 23),
    )


_CcrpCPResourceServiceProfileName_Type.__name__ = "SnmpAdminString"
_CcrpCPResourceServiceProfileName_Object = MibTableColumn
ccrpCPResourceServiceProfileName = _CcrpCPResourceServiceProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 5, 3, 1, 2),
    _CcrpCPResourceServiceProfileName_Type()
)
ccrpCPResourceServiceProfileName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccrpCPResourceServiceProfileName.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCPResourceServiceProfileName.setDescription("Name of service profile to apply to this resource whenever a new call matching the CP is assigned to the resource. Service profiles are defined via the management console on the system. Assigning a service profile is optional. ")
_CcrpCPResourceOperStatus_Type = CiscoRowOperStatus
_CcrpCPResourceOperStatus_Object = MibTableColumn
ccrpCPResourceOperStatus = _CcrpCPResourceOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 5, 3, 1, 3),
    _CcrpCPResourceOperStatus_Type()
)
ccrpCPResourceOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccrpCPResourceOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCPResourceOperStatus.setDescription("A control object to indicate the operational status of this entry. This object is used to determine that the dependencies for this entry are valid and active. This entry is dependent on entries in ccrpResourceTable and ccrpCustomerProfileTable. ")
_CcrpCPResourceRowStatus_Type = RowStatus
_CcrpCPResourceRowStatus_Object = MibTableColumn
ccrpCPResourceRowStatus = _CcrpCPResourceRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 5, 3, 1, 4),
    _CcrpCPResourceRowStatus_Type()
)
ccrpCPResourceRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccrpCPResourceRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCPResourceRowStatus.setDescription("The status of this conceptual row. An entry may not exist in the active(1) state unless all objects in the entry have an appropriate value. All values of RowStatus are allowed. ")
_CcrpCPVGTable_Object = MibTable
ccrpCPVGTable = _CcrpCPVGTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 5, 4)
)
if mibBuilder.loadTexts:
    ccrpCPVGTable.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCPVGTable.setDescription("Table identifying VPDN groups for customer profiles. ")
_CcrpCPVGEntry_Object = MibTableRow
ccrpCPVGEntry = _CcrpCPVGEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 5, 4, 1)
)
ccrpCPVGEntry.setIndexNames(
    (0, "CISCO-CALL-RESOURCE-POOL-MIB", "ccrpCPName"),
    (1, "CISCO-CALL-RESOURCE-POOL-MIB", "ccrpCPVGName"),
)
if mibBuilder.loadTexts:
    ccrpCPVGEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCPVGEntry.setDescription(" Each entry identifies a VPDN group for a customer profile. Each customer profile may have multiple VPDN groups associated with it. A VPDN group may be associated with more than one customer profile. Entries in this table may be created and deleted via the ccrpCPVGRowStatus object or the management console on the system. Using SNMP, rows are created by a SET request setting the value of ccrpCPVGRowStatus to 'createAndGo' or 'createAndWait'. Rows are deleted by a SET request setting the value of ccrpCPVGRowStatus to 'destroy'. Creating a new row with a value of ccrpCPName which does not yet exist in ccrpCustomerProfileTable or a value of ccrpCPVGName which has not been configured will cause the new row's ccrpCPDnisGroupOperStatus to have the value 'missingDependency'. Existing rows may be modified when the row is active. ")


class _CcrpCPVGName_Type(SnmpAdminString):
    """Custom type ccrpCPVGName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 23),
    )


_CcrpCPVGName_Type.__name__ = "SnmpAdminString"
_CcrpCPVGName_Object = MibTableColumn
ccrpCPVGName = _CcrpCPVGName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 5, 4, 1, 1),
    _CcrpCPVGName_Type()
)
ccrpCPVGName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccrpCPVGName.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCPVGName.setDescription("Name for VPDN group for this customer profile. ")
_CcrpCPVGOperStatus_Type = CiscoRowOperStatus
_CcrpCPVGOperStatus_Object = MibTableColumn
ccrpCPVGOperStatus = _CcrpCPVGOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 5, 4, 1, 2),
    _CcrpCPVGOperStatus_Type()
)
ccrpCPVGOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccrpCPVGOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCPVGOperStatus.setDescription("A control object to indicate the operational status of this entry. This object is used to determine that the dependencies for this entry are valid and active. This entry is dependent on entries in the ccrpCustomerProfileTable and VPDN group in system configuration. ")
_CcrpCPVGRowStatus_Type = RowStatus
_CcrpCPVGRowStatus_Object = MibTableColumn
ccrpCPVGRowStatus = _CcrpCPVGRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 1, 5, 4, 1, 3),
    _CcrpCPVGRowStatus_Type()
)
ccrpCPVGRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccrpCPVGRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCPVGRowStatus.setDescription("The status of this conceptual row. An entry may not exist in the active(1) state unless all objects in the entry have an appropriate value. All values of RowStatus are allowed. ")
_CcrpStatistics_ObjectIdentity = ObjectIdentity
ccrpStatistics = _CcrpStatistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 2)
)
_CcrpCPStatistics_ObjectIdentity = ObjectIdentity
ccrpCPStatistics = _CcrpCPStatistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 2, 1)
)
_CcrpCPStatisticsTable_Object = MibTable
ccrpCPStatisticsTable = _CcrpCPStatisticsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 2, 1, 1)
)
if mibBuilder.loadTexts:
    ccrpCPStatisticsTable.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCPStatisticsTable.setDescription("Table of customer profile statistics. The information provided in this table may be used to better understand usage of network resources and improve capacity planning. ")
_CcrpCPStatisticsEntry_Object = MibTableRow
ccrpCPStatisticsEntry = _CcrpCPStatisticsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 2, 1, 1, 1)
)
if mibBuilder.loadTexts:
    ccrpCPStatisticsEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCPStatisticsEntry.setDescription("An entry in the table, containing statistics about a single customer profile. An entry is created for each customer profile within the ccrpCustomerProfileTable. ")
_CcrpCPActiveSessions_Type = Gauge32
_CcrpCPActiveSessions_Object = MibTableColumn
ccrpCPActiveSessions = _CcrpCPActiveSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 2, 1, 1, 1, 1),
    _CcrpCPActiveSessions_Type()
)
ccrpCPActiveSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccrpCPActiveSessions.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCPActiveSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    ccrpCPActiveSessions.setDescription("Number of active sessions for this customer profile.")
_CcrpCPActiveOverflowSessions_Type = Gauge32
_CcrpCPActiveOverflowSessions_Object = MibTableColumn
ccrpCPActiveOverflowSessions = _CcrpCPActiveOverflowSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 2, 1, 1, 1, 2),
    _CcrpCPActiveOverflowSessions_Type()
)
ccrpCPActiveOverflowSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccrpCPActiveOverflowSessions.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCPActiveOverflowSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    ccrpCPActiveOverflowSessions.setDescription(" Number of active sessions which are overflow sessions for this customer profile. Overflow sessions are those calls which arrived and were accepted when the customer profile's ccrpCPActiveSessions >= ccrpCPSessionLimit. ")
_CcrpCPTotalSessions_Type = Counter32
_CcrpCPTotalSessions_Object = MibTableColumn
ccrpCPTotalSessions = _CcrpCPTotalSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 2, 1, 1, 1, 3),
    _CcrpCPTotalSessions_Type()
)
ccrpCPTotalSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccrpCPTotalSessions.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCPTotalSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    ccrpCPTotalSessions.setDescription("Total number of sessions for this customer profile since last system re-initialization. Includes non-overflow and overflow sessions. Includes all calls which were answered, including those which may have been terminated due to post-answer resource restrictions or authorization failures. ")
_CcrpCPTotalOverflowSessions_Type = Counter32
_CcrpCPTotalOverflowSessions_Object = MibTableColumn
ccrpCPTotalOverflowSessions = _CcrpCPTotalOverflowSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 2, 1, 1, 1, 4),
    _CcrpCPTotalOverflowSessions_Type()
)
ccrpCPTotalOverflowSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccrpCPTotalOverflowSessions.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCPTotalOverflowSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    ccrpCPTotalOverflowSessions.setDescription("Total number of overflow sessions for this customer profile since last system re-initialization. Includes all calls which were answered and identified as overflow sessions, including those which may have been terminated due to post-answer resource limits or authorization failures. ")
_CcrpCPNumberOverflowState_Type = Counter32
_CcrpCPNumberOverflowState_Object = MibTableColumn
ccrpCPNumberOverflowState = _CcrpCPNumberOverflowState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 2, 1, 1, 1, 5),
    _CcrpCPNumberOverflowState_Type()
)
ccrpCPNumberOverflowState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccrpCPNumberOverflowState.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCPNumberOverflowState.setUnits("occurrences")
if mibBuilder.loadTexts:
    ccrpCPNumberOverflowState.setDescription("Number of times this customer profile has been in an overflow state since last system re-initialization. The customer profile is in overflow state when ccrpCPActiveSessions > ccrpCPSessionLimit. If overflow is not allowed for this profile, this value is always zero. ")
_CcrpCPNumberMaxState_Type = Counter32
_CcrpCPNumberMaxState_Object = MibTableColumn
ccrpCPNumberMaxState = _CcrpCPNumberMaxState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 2, 1, 1, 1, 6),
    _CcrpCPNumberMaxState_Type()
)
ccrpCPNumberMaxState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccrpCPNumberMaxState.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCPNumberMaxState.setUnits("occurrences")
if mibBuilder.loadTexts:
    ccrpCPNumberMaxState.setDescription("Number of times this customer profile has reached its maximum allowed active sessions, including overflow sessions since last system re-initialization. The customer profile is in maximum state under the following conditions: Overflow allowed and limited ccrpCPActiveSessions = ccrpCPSessionLimit + ccrpCPOverflowSize. Overflow not allowed ccrpCPActiveSessions = ccrpCPSessionLimit. If overflow is allowed, but not limited by ccrpCPOverflow, this value will always be zero. ")
_CcrpCPOverflowTime_Type = TimeTicks
_CcrpCPOverflowTime_Object = MibTableColumn
ccrpCPOverflowTime = _CcrpCPOverflowTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 2, 1, 1, 1, 7),
    _CcrpCPOverflowTime_Type()
)
ccrpCPOverflowTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccrpCPOverflowTime.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCPOverflowTime.setDescription("The amount of time that this customer profile has been in overflow state since last system re-initialization. The customer profile is in overflow state when ccrpCPActiveSessions > ccrpCPSessionLimit. ")
_CcrpCPMaxStateTime_Type = TimeTicks
_CcrpCPMaxStateTime_Object = MibTableColumn
ccrpCPMaxStateTime = _CcrpCPMaxStateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 2, 1, 1, 1, 8),
    _CcrpCPMaxStateTime_Type()
)
ccrpCPMaxStateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccrpCPMaxStateTime.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCPMaxStateTime.setDescription("The amount of time that this customer profile has reached its maximum allowed active sessions since last system re- initialization. The customer profile is in maximum state under the following conditions: Overflow allowed and limited ccrpCPActiveSessions = ccrpCPSessionLimit + ccrpCPOverflowSize. Overflow not allowed ccrpCPActiveSessions = ccrpCPSessionLimit. If overflow is allowed, but not limited by ccrpCPOverflow, this value will always be zero. ")
_CcrpCPPeakActiveSessions_Type = Gauge32
_CcrpCPPeakActiveSessions_Object = MibTableColumn
ccrpCPPeakActiveSessions = _CcrpCPPeakActiveSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 2, 1, 1, 1, 9),
    _CcrpCPPeakActiveSessions_Type()
)
ccrpCPPeakActiveSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccrpCPPeakActiveSessions.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCPPeakActiveSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    ccrpCPPeakActiveSessions.setDescription("The maximum number of active sessions which has occurred for this customer profile since last system re-initialization. This is the maximum value of ccrpCPActiveSessions since last system re-initialization. This includes non-overflow and overflow sessions. The peak value for the overflow sessions may be computed by subtracting the value of ccrpCPSessionLimit from this value. ")
_CcrpCPOverflowRejected_Type = Counter32
_CcrpCPOverflowRejected_Object = MibTableColumn
ccrpCPOverflowRejected = _CcrpCPOverflowRejected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 2, 1, 1, 1, 10),
    _CcrpCPOverflowRejected_Type()
)
ccrpCPOverflowRejected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccrpCPOverflowRejected.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCPOverflowRejected.setUnits("call attempts")
if mibBuilder.loadTexts:
    ccrpCPOverflowRejected.setDescription("Number of calls rejected due to exceeding allowed simultaneous sessions for this customer profile since last system re-initialization. If overflow is not allowed for this profile, this counts the number of times calls arrived when ccrpCPActiveSessions = ccrpCPSessionLimit. If overflow is allowed, this counts the number of time calls arrived when ccrpCPActiveSessions = ccrpCPSessionLimit + ccrpCPOverflow. If overflow is allowed, but not limited by ccrpCPOverflow, this value is always zero. Includes calls which were answered, then terminated due to post-answer session counting restrictions for the customer profile. Does not include calls terminated due to post-answer resource limits or post-answer authorization failures beyond customer profile authorizations. ")
_CcrpCPResourceRejected_Type = Counter32
_CcrpCPResourceRejected_Object = MibTableColumn
ccrpCPResourceRejected = _CcrpCPResourceRejected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 2, 1, 1, 1, 11),
    _CcrpCPResourceRejected_Type()
)
ccrpCPResourceRejected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccrpCPResourceRejected.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCPResourceRejected.setUnits("call attempts")
if mibBuilder.loadTexts:
    ccrpCPResourceRejected.setDescription("Number of calls rejected due to unavailable resources for this customer profile since last system re-initialization. Includes calls which were answered then terminated due to post-answer resource restrictions. ")
_CcrpDnisStatistics_ObjectIdentity = ObjectIdentity
ccrpDnisStatistics = _CcrpDnisStatistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 2, 2)
)


class _CcrpDnisStatisticsTableMaxEntries_Type(Unsigned32):
    """Custom type ccrpDnisStatisticsTableMaxEntries based on Unsigned32"""
    defaultValue = 0


_CcrpDnisStatisticsTableMaxEntries_Type.__name__ = "Unsigned32"
_CcrpDnisStatisticsTableMaxEntries_Object = MibScalar
ccrpDnisStatisticsTableMaxEntries = _CcrpDnisStatisticsTableMaxEntries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 2, 2, 1),
    _CcrpDnisStatisticsTableMaxEntries_Type()
)
ccrpDnisStatisticsTableMaxEntries.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccrpDnisStatisticsTableMaxEntries.setStatus("current")
if mibBuilder.loadTexts:
    ccrpDnisStatisticsTableMaxEntries.setDescription("The limit on the number of entries that the ccrpDnisStatisticsTable may contain. When this table is full, any new DNIS values will be ignored. A value of 0 will prevent any DNIS statistics from being retained. If this value is set to 0 after entries already exist in the table, those entries will be deleted. Reducing the value will truncate the table based on the sort order of the index. The range for this value is from 0 to a system specific number specified by ccrpDnisStatisticsTableSystemMax. ")
_CcrpDnisStatisticsTableSystemMax_Type = Unsigned32
_CcrpDnisStatisticsTableSystemMax_Object = MibScalar
ccrpDnisStatisticsTableSystemMax = _CcrpDnisStatisticsTableSystemMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 2, 2, 2),
    _CcrpDnisStatisticsTableSystemMax_Type()
)
ccrpDnisStatisticsTableSystemMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccrpDnisStatisticsTableSystemMax.setStatus("current")
if mibBuilder.loadTexts:
    ccrpDnisStatisticsTableSystemMax.setDescription("The system specific limit on the number of entries that the ccrpDnisStatisticsTable may contain. This is the maximum value that will be accepted for ccrpDnisStatisticsTableMaxEntries. ")
_CcrpDnisStatisticsTableLengthExceeded_Type = Counter32
_CcrpDnisStatisticsTableLengthExceeded_Object = MibScalar
ccrpDnisStatisticsTableLengthExceeded = _CcrpDnisStatisticsTableLengthExceeded_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 2, 2, 3),
    _CcrpDnisStatisticsTableLengthExceeded_Type()
)
ccrpDnisStatisticsTableLengthExceeded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccrpDnisStatisticsTableLengthExceeded.setStatus("current")
if mibBuilder.loadTexts:
    ccrpDnisStatisticsTableLengthExceeded.setDescription("The number of times a new DNIS has been ignored due to the ccrpDnisStatisticsTableMaxLength having been reached since last system re-initialization. When the table is full, this counter is incremented both for each new DNIS arriving, as well as every time the same DNIS arrives. ")
_CcrpDnisStatisticsTable_Object = MibTable
ccrpDnisStatisticsTable = _CcrpDnisStatisticsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 2, 2, 4)
)
if mibBuilder.loadTexts:
    ccrpDnisStatisticsTable.setStatus("current")
if mibBuilder.loadTexts:
    ccrpDnisStatisticsTable.setDescription("Table of session counts for individual DNIS numbers. The information provided in this table may be used to better understand usage of network resources and improve capacity planning. ")
_CcrpDnisStatisticsEntry_Object = MibTableRow
ccrpDnisStatisticsEntry = _CcrpDnisStatisticsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 2, 2, 4, 1)
)
ccrpDnisStatisticsEntry.setIndexNames(
    (1, "CISCO-CALL-RESOURCE-POOL-MIB", "ccrpDnisStatisticsDnisNumber"),
)
if mibBuilder.loadTexts:
    ccrpDnisStatisticsEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccrpDnisStatisticsEntry.setDescription("An entry in the table, containing session counts for a single DNIS number. The DNIS does not need to be a member of a DNIS group or be associated with a customer profile to appear in this table. Entries are created as a result of a call being received by the system with the DNIS number. ")
_CcrpDnisStatisticsDnisNumber_Type = CcrpPhoneNumber
_CcrpDnisStatisticsDnisNumber_Object = MibTableColumn
ccrpDnisStatisticsDnisNumber = _CcrpDnisStatisticsDnisNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 2, 2, 4, 1, 1),
    _CcrpDnisStatisticsDnisNumber_Type()
)
ccrpDnisStatisticsDnisNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccrpDnisStatisticsDnisNumber.setStatus("current")
if mibBuilder.loadTexts:
    ccrpDnisStatisticsDnisNumber.setDescription("DNIS associated with call")


class _CcrpDnisStatisticsGroupName_Type(SnmpAdminString):
    """Custom type ccrpDnisStatisticsGroupName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 23),
    )


_CcrpDnisStatisticsGroupName_Type.__name__ = "SnmpAdminString"
_CcrpDnisStatisticsGroupName_Object = MibTableColumn
ccrpDnisStatisticsGroupName = _CcrpDnisStatisticsGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 2, 2, 4, 1, 2),
    _CcrpDnisStatisticsGroupName_Type()
)
ccrpDnisStatisticsGroupName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccrpDnisStatisticsGroupName.setStatus("current")
if mibBuilder.loadTexts:
    ccrpDnisStatisticsGroupName.setDescription("Name of DNIS group containing this DNIS. Value corresponds to ccrpDnisGroupName. If DNIS is not a member of a DNIS group, this value is a zero-length string. ")
_CcrpDnisActiveSessions_Type = Gauge32
_CcrpDnisActiveSessions_Object = MibTableColumn
ccrpDnisActiveSessions = _CcrpDnisActiveSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 2, 2, 4, 1, 3),
    _CcrpDnisActiveSessions_Type()
)
ccrpDnisActiveSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccrpDnisActiveSessions.setStatus("current")
if mibBuilder.loadTexts:
    ccrpDnisActiveSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    ccrpDnisActiveSessions.setDescription("Number of active sessions for this DNIS in the customer profile. Includes non-overflow and overflow sessions. ")
_CcrpDnisTotalSessions_Type = Counter32
_CcrpDnisTotalSessions_Object = MibTableColumn
ccrpDnisTotalSessions = _CcrpDnisTotalSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 2, 2, 4, 1, 4),
    _CcrpDnisTotalSessions_Type()
)
ccrpDnisTotalSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccrpDnisTotalSessions.setStatus("current")
if mibBuilder.loadTexts:
    ccrpDnisTotalSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    ccrpDnisTotalSessions.setDescription("Total number of sessions for this DNIS in the customer profile since last system re-initialization. Includes non-overflow and overflow sessions. Includes all calls which were answered then terminated by post-answer restrictions for authorization failures. ")
_CcrpDnisPeakActiveSessions_Type = Gauge32
_CcrpDnisPeakActiveSessions_Object = MibTableColumn
ccrpDnisPeakActiveSessions = _CcrpDnisPeakActiveSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 2, 2, 4, 1, 5),
    _CcrpDnisPeakActiveSessions_Type()
)
ccrpDnisPeakActiveSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccrpDnisPeakActiveSessions.setStatus("current")
if mibBuilder.loadTexts:
    ccrpDnisPeakActiveSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    ccrpDnisPeakActiveSessions.setDescription("The maximum number of active sessions which has occurred for this DNIS since last system re-initialization. Includes non-overflow and overflow sessions. ")
_CcrpDnisCallTypeRejected_Type = Counter32
_CcrpDnisCallTypeRejected_Object = MibTableColumn
ccrpDnisCallTypeRejected = _CcrpDnisCallTypeRejected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 2, 2, 4, 1, 6),
    _CcrpDnisCallTypeRejected_Type()
)
ccrpDnisCallTypeRejected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccrpDnisCallTypeRejected.setStatus("current")
if mibBuilder.loadTexts:
    ccrpDnisCallTypeRejected.setUnits("sessions")
if mibBuilder.loadTexts:
    ccrpDnisCallTypeRejected.setDescription("Number of calls with this DNIS which were rejected due to call type mismatch, as defined in the ccrpCallDiscriminatorTable, since last system re-initialization. ")
_CcrpCDStatistics_ObjectIdentity = ObjectIdentity
ccrpCDStatistics = _CcrpCDStatistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 2, 3)
)
_CcrpCDStatisticsTable_Object = MibTable
ccrpCDStatisticsTable = _CcrpCDStatisticsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 2, 3, 1)
)
if mibBuilder.loadTexts:
    ccrpCDStatisticsTable.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCDStatisticsTable.setDescription("Table of call discriminator statistics. The information provided in this table may be used to better understand usage of network resources and improve capacity planning. ")
_CcrpCDStatisticsEntry_Object = MibTableRow
ccrpCDStatisticsEntry = _CcrpCDStatisticsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 2, 3, 1, 1)
)
if mibBuilder.loadTexts:
    ccrpCDStatisticsEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCDStatisticsEntry.setDescription("An entry in the table, containing statistics about a single call discriminator definition. An entry is created for each call discriminator within the ccrpCallDiscriminatorTable. ")
_CcrpCDRejected_Type = Counter32
_CcrpCDRejected_Object = MibTableColumn
ccrpCDRejected = _CcrpCDRejected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 1, 2, 3, 1, 1, 1),
    _CcrpCDRejected_Type()
)
ccrpCDRejected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccrpCDRejected.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCDRejected.setUnits("sessions")
if mibBuilder.loadTexts:
    ccrpCDRejected.setDescription("Number of calls rejected due to matching this call discriminator definition, as defined in the ccrpCallDiscriminatorTable, since last system re-initialization. ")
_CcrpMIBNotificationPrefix_ObjectIdentity = ObjectIdentity
ccrpMIBNotificationPrefix = _CcrpMIBNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 2)
)
_CcrpMIBConformance_ObjectIdentity = ObjectIdentity
ccrpMIBConformance = _CcrpMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 3)
)
_CcrpMIBCompliances_ObjectIdentity = ObjectIdentity
ccrpMIBCompliances = _CcrpMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 3, 1)
)
_CcrpMIBGroups_ObjectIdentity = ObjectIdentity
ccrpMIBGroups = _CcrpMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 3, 2)
)
ccrpCustomerProfileEntry.registerAugmentions(
    ("CISCO-CALL-RESOURCE-POOL-MIB",
     "ccrpCPStatisticsEntry")
)
ccrpCPStatisticsEntry.setIndexNames(*ccrpCustomerProfileEntry.getIndexNames())
ccrpCallDiscriminatorEntry.registerAugmentions(
    ("CISCO-CALL-RESOURCE-POOL-MIB",
     "ccrpCDStatisticsEntry")
)
ccrpCDStatisticsEntry.setIndexNames(*ccrpCallDiscriminatorEntry.getIndexNames())

# Managed Objects groups

ccrpGeneralConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 3, 2, 1)
)
ccrpGeneralConfigGroup.setObjects(
      *(("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpNoCPCallTreatment"),
        ("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpNoResourceCallTreatment"))
)
if mibBuilder.loadTexts:
    ccrpGeneralConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccrpGeneralConfigGroup.setDescription("A collection of objects providing general Call Resource Pool configuration. ")

ccrpDnisConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 3, 2, 2)
)
ccrpDnisConfigGroup.setObjects(
      *(("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpDnisGroupRowStatus"),
        ("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpDnisGroupCallType"),
        ("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpDnisGroupCallTypeOperStatus"),
        ("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpDnisGroupCallTypeRowStatus"))
)
if mibBuilder.loadTexts:
    ccrpDnisConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccrpDnisConfigGroup.setDescription("Objects for configuring a named collection of DNIS numbers. ")

ccrpCDConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 3, 2, 3)
)
ccrpCDConfigGroup.setObjects(
      *(("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpCDCallType"),
        ("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpCDRowStatus"),
        ("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpCDDiscriminatedGroupOperStatus"),
        ("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpCDDiscriminatedGroupRowStatus"))
)
if mibBuilder.loadTexts:
    ccrpCDConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCDConfigGroup.setDescription("Objects for configuring a call discriminators. ")

ccrpResourceConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 3, 2, 4)
)
ccrpResourceConfigGroup.setObjects(
      *(("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpResourcePortBased"),
        ("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpResourceLimit"),
        ("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpResourceGroupOperStatus"),
        ("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpResourceGroupRowStatus"),
        ("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpResourceRangeStartPort"),
        ("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpResourceRangeEndPort"),
        ("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpResourceRangeOperStatus"),
        ("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpResourceRangeRowStatus"))
)
if mibBuilder.loadTexts:
    ccrpResourceConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccrpResourceConfigGroup.setDescription("Objects for configuring resource groups. ")

ccrpCPConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 3, 2, 5)
)
ccrpCPConfigGroup.setObjects(
      *(("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpCPSessionLimit"),
        ("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpCPOverflow"),
        ("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpCPRowStatus"),
        ("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpCPDnisGroupOperStatus"),
        ("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpCPDnisGroupRowStatus"),
        ("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpCPResourceServiceProfileName"),
        ("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpCPResourceOperStatus"),
        ("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpCPResourceRowStatus"),
        ("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpCPVGOperStatus"),
        ("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpCPVGRowStatus"))
)
if mibBuilder.loadTexts:
    ccrpCPConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCPConfigGroup.setDescription("Objects for configuring customer profiles. ")

ccrpCPStatisticsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 3, 2, 6)
)
ccrpCPStatisticsGroup.setObjects(
      *(("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpCPActiveSessions"),
        ("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpCPActiveOverflowSessions"),
        ("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpCPTotalSessions"),
        ("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpCPTotalOverflowSessions"),
        ("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpCPNumberOverflowState"),
        ("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpCPNumberMaxState"),
        ("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpCPOverflowTime"),
        ("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpCPMaxStateTime"),
        ("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpCPPeakActiveSessions"),
        ("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpCPOverflowRejected"),
        ("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpCPResourceRejected"))
)
if mibBuilder.loadTexts:
    ccrpCPStatisticsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCPStatisticsGroup.setDescription("Objects for providing customer profile statistics. ")

ccrpDnisStatisticsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 3, 2, 7)
)
ccrpDnisStatisticsGroup.setObjects(
      *(("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpDnisStatisticsTableMaxEntries"),
        ("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpDnisStatisticsTableSystemMax"),
        ("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpDnisStatisticsTableLengthExceeded"),
        ("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpDnisStatisticsGroupName"),
        ("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpDnisActiveSessions"),
        ("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpDnisTotalSessions"),
        ("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpDnisPeakActiveSessions"),
        ("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpDnisCallTypeRejected"))
)
if mibBuilder.loadTexts:
    ccrpDnisStatisticsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccrpDnisStatisticsGroup.setDescription("Objects for providing DNIS statistics. ")

ccrpCDStatisticsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 3, 2, 8)
)
ccrpCDStatisticsGroup.setObjects(
    ("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpCDRejected")
)
if mibBuilder.loadTexts:
    ccrpCDStatisticsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccrpCDStatisticsGroup.setDescription("Objects for providing call discriminator statistics. ")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ccrpMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 124, 3, 1, 1)
)
ccrpMIBCompliance.setObjects(
      *(("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpGeneralConfigGroup"),
        ("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpDnisConfigGroup"),
        ("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpCDConfigGroup"),
        ("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpResourceConfigGroup"),
        ("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpCPConfigGroup"),
        ("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpCPStatisticsGroup"),
        ("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpDnisStatisticsGroup"),
        ("CISCO-CALL-RESOURCE-POOL-MIB", "ccrpCDStatisticsGroup"))
)
if mibBuilder.loadTexts:
    ccrpMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccrpMIBCompliance.setDescription("The compliance statement for entities which implement the CISCO CALL RESOURCE POOL MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CALL-RESOURCE-POOL-MIB",
    **{"CcrpPhoneNumber": CcrpPhoneNumber,
       "CcrpPhoneNumberPattern": CcrpPhoneNumberPattern,
       "PhysicalPosition": PhysicalPosition,
       "ciscoCallResourcePoolMIB": ciscoCallResourcePoolMIB,
       "cCallResourcePoolMIBObjects": cCallResourcePoolMIBObjects,
       "ccrpConfiguration": ccrpConfiguration,
       "ccrpGeneralConfig": ccrpGeneralConfig,
       "ccrpNoCPCallTreatment": ccrpNoCPCallTreatment,
       "ccrpNoResourceCallTreatment": ccrpNoResourceCallTreatment,
       "ccrpDnisConfig": ccrpDnisConfig,
       "ccrpDnisGroupTable": ccrpDnisGroupTable,
       "ccrpDnisGroupEntry": ccrpDnisGroupEntry,
       "ccrpDnisGroupName": ccrpDnisGroupName,
       "ccrpDnisGroupMember": ccrpDnisGroupMember,
       "ccrpDnisGroupRowStatus": ccrpDnisGroupRowStatus,
       "ccrpDnisGroupCallTypeTable": ccrpDnisGroupCallTypeTable,
       "ccrpDnisGroupCallTypeEntry": ccrpDnisGroupCallTypeEntry,
       "ccrpDnisGroupCallType": ccrpDnisGroupCallType,
       "ccrpDnisGroupCallTypeOperStatus": ccrpDnisGroupCallTypeOperStatus,
       "ccrpDnisGroupCallTypeRowStatus": ccrpDnisGroupCallTypeRowStatus,
       "ccrpCallDiscriminatorConfig": ccrpCallDiscriminatorConfig,
       "ccrpCallDiscriminatorTable": ccrpCallDiscriminatorTable,
       "ccrpCallDiscriminatorEntry": ccrpCallDiscriminatorEntry,
       "ccrpCDName": ccrpCDName,
       "ccrpCDCallType": ccrpCDCallType,
       "ccrpCDRowStatus": ccrpCDRowStatus,
       "ccrpCDDiscriminatedGrpTable": ccrpCDDiscriminatedGrpTable,
       "ccrpCDDiscriminatedGrpEntry": ccrpCDDiscriminatedGrpEntry,
       "ccrpCDDiscriminatedGroupName": ccrpCDDiscriminatedGroupName,
       "ccrpCDDiscriminatedGroupType": ccrpCDDiscriminatedGroupType,
       "ccrpCDDiscriminatedGroupOperStatus": ccrpCDDiscriminatedGroupOperStatus,
       "ccrpCDDiscriminatedGroupRowStatus": ccrpCDDiscriminatedGroupRowStatus,
       "ccrpResourceConfig": ccrpResourceConfig,
       "ccrpResourceTable": ccrpResourceTable,
       "ccrpResourceEntry": ccrpResourceEntry,
       "ccrpResourceName": ccrpResourceName,
       "ccrpResourcePortBased": ccrpResourcePortBased,
       "ccrpResourceLimit": ccrpResourceLimit,
       "ccrpResourceGroupOperStatus": ccrpResourceGroupOperStatus,
       "ccrpResourceGroupRowStatus": ccrpResourceGroupRowStatus,
       "ccrpResourceRangeTable": ccrpResourceRangeTable,
       "ccrpResourceRangeEntry": ccrpResourceRangeEntry,
       "ccrpResourceRangeIndex": ccrpResourceRangeIndex,
       "ccrpResourceRangeStartPort": ccrpResourceRangeStartPort,
       "ccrpResourceRangeEndPort": ccrpResourceRangeEndPort,
       "ccrpResourceRangeOperStatus": ccrpResourceRangeOperStatus,
       "ccrpResourceRangeRowStatus": ccrpResourceRangeRowStatus,
       "ccrpCustomerProfileConfig": ccrpCustomerProfileConfig,
       "ccrpCustomerProfileTable": ccrpCustomerProfileTable,
       "ccrpCustomerProfileEntry": ccrpCustomerProfileEntry,
       "ccrpCPName": ccrpCPName,
       "ccrpCPSessionLimit": ccrpCPSessionLimit,
       "ccrpCPOverflow": ccrpCPOverflow,
       "ccrpCPRowStatus": ccrpCPRowStatus,
       "ccrpCPDnisGrpTable": ccrpCPDnisGrpTable,
       "ccrpCPDnisGrpEntry": ccrpCPDnisGrpEntry,
       "ccrpCPDnisGroupOperStatus": ccrpCPDnisGroupOperStatus,
       "ccrpCPDnisGroupRowStatus": ccrpCPDnisGroupRowStatus,
       "ccrpCPResourceGrpTable": ccrpCPResourceGrpTable,
       "ccrpCPResourceGrpEntry": ccrpCPResourceGrpEntry,
       "ccrpCPResourceCallType": ccrpCPResourceCallType,
       "ccrpCPResourceServiceProfileName": ccrpCPResourceServiceProfileName,
       "ccrpCPResourceOperStatus": ccrpCPResourceOperStatus,
       "ccrpCPResourceRowStatus": ccrpCPResourceRowStatus,
       "ccrpCPVGTable": ccrpCPVGTable,
       "ccrpCPVGEntry": ccrpCPVGEntry,
       "ccrpCPVGName": ccrpCPVGName,
       "ccrpCPVGOperStatus": ccrpCPVGOperStatus,
       "ccrpCPVGRowStatus": ccrpCPVGRowStatus,
       "ccrpStatistics": ccrpStatistics,
       "ccrpCPStatistics": ccrpCPStatistics,
       "ccrpCPStatisticsTable": ccrpCPStatisticsTable,
       "ccrpCPStatisticsEntry": ccrpCPStatisticsEntry,
       "ccrpCPActiveSessions": ccrpCPActiveSessions,
       "ccrpCPActiveOverflowSessions": ccrpCPActiveOverflowSessions,
       "ccrpCPTotalSessions": ccrpCPTotalSessions,
       "ccrpCPTotalOverflowSessions": ccrpCPTotalOverflowSessions,
       "ccrpCPNumberOverflowState": ccrpCPNumberOverflowState,
       "ccrpCPNumberMaxState": ccrpCPNumberMaxState,
       "ccrpCPOverflowTime": ccrpCPOverflowTime,
       "ccrpCPMaxStateTime": ccrpCPMaxStateTime,
       "ccrpCPPeakActiveSessions": ccrpCPPeakActiveSessions,
       "ccrpCPOverflowRejected": ccrpCPOverflowRejected,
       "ccrpCPResourceRejected": ccrpCPResourceRejected,
       "ccrpDnisStatistics": ccrpDnisStatistics,
       "ccrpDnisStatisticsTableMaxEntries": ccrpDnisStatisticsTableMaxEntries,
       "ccrpDnisStatisticsTableSystemMax": ccrpDnisStatisticsTableSystemMax,
       "ccrpDnisStatisticsTableLengthExceeded": ccrpDnisStatisticsTableLengthExceeded,
       "ccrpDnisStatisticsTable": ccrpDnisStatisticsTable,
       "ccrpDnisStatisticsEntry": ccrpDnisStatisticsEntry,
       "ccrpDnisStatisticsDnisNumber": ccrpDnisStatisticsDnisNumber,
       "ccrpDnisStatisticsGroupName": ccrpDnisStatisticsGroupName,
       "ccrpDnisActiveSessions": ccrpDnisActiveSessions,
       "ccrpDnisTotalSessions": ccrpDnisTotalSessions,
       "ccrpDnisPeakActiveSessions": ccrpDnisPeakActiveSessions,
       "ccrpDnisCallTypeRejected": ccrpDnisCallTypeRejected,
       "ccrpCDStatistics": ccrpCDStatistics,
       "ccrpCDStatisticsTable": ccrpCDStatisticsTable,
       "ccrpCDStatisticsEntry": ccrpCDStatisticsEntry,
       "ccrpCDRejected": ccrpCDRejected,
       "ccrpMIBNotificationPrefix": ccrpMIBNotificationPrefix,
       "ccrpMIBConformance": ccrpMIBConformance,
       "ccrpMIBCompliances": ccrpMIBCompliances,
       "ccrpMIBCompliance": ccrpMIBCompliance,
       "ccrpMIBGroups": ccrpMIBGroups,
       "ccrpGeneralConfigGroup": ccrpGeneralConfigGroup,
       "ccrpDnisConfigGroup": ccrpDnisConfigGroup,
       "ccrpCDConfigGroup": ccrpCDConfigGroup,
       "ccrpResourceConfigGroup": ccrpResourceConfigGroup,
       "ccrpCPConfigGroup": ccrpCPConfigGroup,
       "ccrpCPStatisticsGroup": ccrpCPStatisticsGroup,
       "ccrpDnisStatisticsGroup": ccrpDnisStatisticsGroup,
       "ccrpCDStatisticsGroup": ccrpCDStatisticsGroup}
)
