# SNMP MIB module (CISCO-SNMP-VACM-EXT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SNMP-VACM-EXT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:04:51 2026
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

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

(vacmSecurityModel,
 vacmSecurityName) = mibBuilder.importSymbols(
    "SNMP-VIEW-BASED-ACM-MIB",
    "vacmSecurityModel",
    "vacmSecurityName")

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
 StorageType,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention")


# MODULE-IDENTITY

ciscoSnmpVacmExtMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 409)
)
if mibBuilder.loadTexts:
    ciscoSnmpVacmExtMIB.setRevisions(
        ("2004-05-19 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoSnmpVacmExtMIB.setLastUpdated("200405190000Z")
if mibBuilder.loadTexts:
    ciscoSnmpVacmExtMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoSnmpVacmExtMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoSnmpVacmExtMIB.setDescription("The management information definitions to extend the View-based Access Control Model (RFC3415) for SNMP. This MIB extends the 'SNMP-VIEW-BASED-ACM-MIB' to allow each combination of a 'securityModel' and a 'securityName' to be mapped into additional groupNames. The groups identified by these mappings are in addition to those identified by 'vacmGroupName' of the 'vacmSecurityToGroupTable'. ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoSnmpVacmExtMIBObjects_ObjectIdentity = ObjectIdentity
ciscoSnmpVacmExtMIBObjects = _CiscoSnmpVacmExtMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 409, 1)
)
_CvacmSecurityToGroupTable_Object = MibTable
cvacmSecurityToGroupTable = _CvacmSecurityToGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 409, 1, 1)
)
if mibBuilder.loadTexts:
    cvacmSecurityToGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    cvacmSecurityToGroupTable.setReference(" [RFC3415] View-based Access Control Model (VACM) for the Simple Network Management Protocol (SNMP), STD 62 . ")
if mibBuilder.loadTexts:
    cvacmSecurityToGroupTable.setDescription("An Extension table to the 'vacmSecurityToGroupTable' defined in 'SNMP-VIEW-BASED-ACM-MIB. This table provides a mechanism to map a combination of 'securityModel' and 'securityName' into one or more groups in addition to the 'vacmGroupName' mapped in the 'vacmSecurityToGroupTable'. These groups provide additional access control policies for a principal. The agent must allow the same group mapping entry to be present in both the 'cvacmSecurityToGroupTable' and the 'vacmSecurityToGroupTable'. A row in this table can not exist without a corresponding row for the same combination of 'securityModel' and 'securityName in the 'vacmSecurityToGroupTable'. While creating a row in this table, if there is no corresponding row for the same combination of 'securityModel' and 'securityName in the 'vacmSecurityToGroupTable', the same mapping entry in is created in the 'vacmSecurityToGroupTable' by the agent using the values of instance variables of the entry in this table. The deletion of a row in the 'vacmSecurityToGroupTable' also causes the deletion of all the group mapping entries for the same combination of 'vacmSecurityModel' and 'vacmSecurityName' in the 'cvacmSecurityToGroupTable'. The deletion of a row in this table does not affect 'vacmSecurityToGroupTable'entries. ")
_CvacmSecurityToGroupEntry_Object = MibTableRow
cvacmSecurityToGroupEntry = _CvacmSecurityToGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 409, 1, 1, 1)
)
cvacmSecurityToGroupEntry.setIndexNames(
    (0, "SNMP-VIEW-BASED-ACM-MIB", "vacmSecurityModel"),
    (0, "SNMP-VIEW-BASED-ACM-MIB", "vacmSecurityName"),
    (0, "CISCO-SNMP-VACM-EXT-MIB", "cvacmSecurityGrpName"),
)
if mibBuilder.loadTexts:
    cvacmSecurityToGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvacmSecurityToGroupEntry.setDescription("An entry (conceptual row) in the 'cvacmSecurityToGroupTable'. Each row represents one groupName mapping for the combination of 'securityModel' and 'securityName' in the system. ")


class _CvacmSecurityGrpName_Type(SnmpAdminString):
    """Custom type cvacmSecurityGrpName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CvacmSecurityGrpName_Type.__name__ = "SnmpAdminString"
_CvacmSecurityGrpName_Object = MibTableColumn
cvacmSecurityGrpName = _CvacmSecurityGrpName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 409, 1, 1, 1, 1),
    _CvacmSecurityGrpName_Type()
)
cvacmSecurityGrpName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvacmSecurityGrpName.setStatus("current")
if mibBuilder.loadTexts:
    cvacmSecurityGrpName.setDescription("The name of the group for the mapping represented by this row. This is in addition to the 'vacmGroupName' mapped in the 'vacmSecurityToGroupTable'. For example a user principal represented by 'securityName' maps to a group represented by 'cvacmSecurityGrpName' under a security model represented by 'securityModel'. This groupName is used as index into the 'vacmAccessTable' to select an access control policy. However, a value in this table does not imply that an instance with the value exists in table 'vacmAccesTable'. ")


class _CvacmSecurityGrpStorageType_Type(StorageType):
    """Custom type cvacmSecurityGrpStorageType based on StorageType"""
    defaultValue = 3


_CvacmSecurityGrpStorageType_Type.__name__ = "StorageType"
_CvacmSecurityGrpStorageType_Object = MibTableColumn
cvacmSecurityGrpStorageType = _CvacmSecurityGrpStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 409, 1, 1, 1, 2),
    _CvacmSecurityGrpStorageType_Type()
)
cvacmSecurityGrpStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvacmSecurityGrpStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cvacmSecurityGrpStorageType.setDescription("The storage type for this conceptual row. Conceptual rows having the value 'permanent' need not allow write-access to any columnar objects in the row. ")
_CvacmSecurityGrpStatus_Type = RowStatus
_CvacmSecurityGrpStatus_Object = MibTableColumn
cvacmSecurityGrpStatus = _CvacmSecurityGrpStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 409, 1, 1, 1, 3),
    _CvacmSecurityGrpStatus_Type()
)
cvacmSecurityGrpStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvacmSecurityGrpStatus.setStatus("current")
if mibBuilder.loadTexts:
    cvacmSecurityGrpStatus.setDescription("The status of this conceptual row. The value of this object has no effect on whether other objects in this conceptual row can be modified. ")
_CiscoSnmpVacmExtMIBConformance_ObjectIdentity = ObjectIdentity
ciscoSnmpVacmExtMIBConformance = _CiscoSnmpVacmExtMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 409, 2)
)
_CiscoSnmpVacmExtMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoSnmpVacmExtMIBCompliances = _CiscoSnmpVacmExtMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 409, 2, 1)
)
_CiscoSnmpVacmExtMIBGroups_ObjectIdentity = ObjectIdentity
ciscoSnmpVacmExtMIBGroups = _CiscoSnmpVacmExtMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 409, 2, 2)
)

# Managed Objects groups

ciscoSnmpVacmExtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 409, 2, 2, 1)
)
ciscoSnmpVacmExtGroup.setObjects(
      *(("CISCO-SNMP-VACM-EXT-MIB", "cvacmSecurityGrpStorageType"),
        ("CISCO-SNMP-VACM-EXT-MIB", "cvacmSecurityGrpStatus"))
)
if mibBuilder.loadTexts:
    ciscoSnmpVacmExtGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSnmpVacmExtGroup.setDescription("A collection of objects providing for remote configuration of an SNMP engine which extends the SNMP View-based Access Control Model.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoSnmpVacmExtMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 409, 2, 1, 1)
)
ciscoSnmpVacmExtMIBCompliance.setObjects(
    ("CISCO-SNMP-VACM-EXT-MIB", "ciscoSnmpVacmExtGroup")
)
if mibBuilder.loadTexts:
    ciscoSnmpVacmExtMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSnmpVacmExtMIBCompliance.setDescription("The compliance statement for SNMP engines which implement the CISCO-SNMP-VACM-EXT-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SNMP-VACM-EXT-MIB",
    **{"ciscoSnmpVacmExtMIB": ciscoSnmpVacmExtMIB,
       "ciscoSnmpVacmExtMIBObjects": ciscoSnmpVacmExtMIBObjects,
       "cvacmSecurityToGroupTable": cvacmSecurityToGroupTable,
       "cvacmSecurityToGroupEntry": cvacmSecurityToGroupEntry,
       "cvacmSecurityGrpName": cvacmSecurityGrpName,
       "cvacmSecurityGrpStorageType": cvacmSecurityGrpStorageType,
       "cvacmSecurityGrpStatus": cvacmSecurityGrpStatus,
       "ciscoSnmpVacmExtMIBConformance": ciscoSnmpVacmExtMIBConformance,
       "ciscoSnmpVacmExtMIBCompliances": ciscoSnmpVacmExtMIBCompliances,
       "ciscoSnmpVacmExtMIBCompliance": ciscoSnmpVacmExtMIBCompliance,
       "ciscoSnmpVacmExtMIBGroups": ciscoSnmpVacmExtMIBGroups,
       "ciscoSnmpVacmExtGroup": ciscoSnmpVacmExtGroup}
)
