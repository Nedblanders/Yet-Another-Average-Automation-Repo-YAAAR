# SNMP MIB module (CISCO-ISNS-CLIENT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ISNS-CLIENT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:39:03 2026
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

(CiscoPort,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoPort")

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
 RowStatus,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention")


# MODULE-IDENTITY

ciscoIsnsClientMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 372)
)
if mibBuilder.loadTexts:
    ciscoIsnsClientMIB.setRevisions(
        ("2003-11-10 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoIsnsClientMIB.setLastUpdated("200311100000Z")
if mibBuilder.loadTexts:
    ciscoIsnsClientMIB.setOrganization("Cisco Systems Inc. ")
if mibBuilder.loadTexts:
    ciscoIsnsClientMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553 -NETS E-mail: cs-san@cisco.com")
if mibBuilder.loadTexts:
    ciscoIsnsClientMIB.setDescription("MIB module for monitoring and configuring Internet Storage Name Service (iSNS) client.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoIsnsClientMIBNotifications_ObjectIdentity = ObjectIdentity
ciscoIsnsClientMIBNotifications = _CiscoIsnsClientMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 372, 0)
)
_CiscoIsnsClientMIBMIBObjects_ObjectIdentity = ObjectIdentity
ciscoIsnsClientMIBMIBObjects = _CiscoIsnsClientMIBMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 372, 1)
)
_CIsnsClientConfig_ObjectIdentity = ObjectIdentity
cIsnsClientConfig = _CIsnsClientConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 372, 1, 1)
)
_CIsnsClntServerProfileTable_Object = MibTable
cIsnsClntServerProfileTable = _CIsnsClntServerProfileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 372, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cIsnsClntServerProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    cIsnsClntServerProfileTable.setReference("Internet Storage Name Service, June 2003, Internet Draft.")
if mibBuilder.loadTexts:
    cIsnsClntServerProfileTable.setDescription("This table lists iSNS server profile configured on the local device.")
_CIsnsClntServerProfileEntry_Object = MibTableRow
cIsnsClntServerProfileEntry = _CIsnsClntServerProfileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 372, 1, 1, 1, 1)
)
cIsnsClntServerProfileEntry.setIndexNames(
    (0, "CISCO-ISNS-CLIENT-MIB", "cIsnsClntServerProfileName"),
    (0, "CISCO-ISNS-CLIENT-MIB", "cIsnsClntServerIndex"),
)
if mibBuilder.loadTexts:
    cIsnsClntServerProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    cIsnsClntServerProfileEntry.setDescription("An entry representing an iSNS server profile.")


class _CIsnsClntServerProfileName_Type(SnmpAdminString):
    """Custom type cIsnsClntServerProfileName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CIsnsClntServerProfileName_Type.__name__ = "SnmpAdminString"
_CIsnsClntServerProfileName_Object = MibTableColumn
cIsnsClntServerProfileName = _CIsnsClntServerProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 372, 1, 1, 1, 1, 1),
    _CIsnsClntServerProfileName_Type()
)
cIsnsClntServerProfileName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cIsnsClntServerProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cIsnsClntServerProfileName.setDescription("An arbitrary string value, which identifies an iSNS server profile.")


class _CIsnsClntServerIndex_Type(Unsigned32):
    """Custom type cIsnsClntServerIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CIsnsClntServerIndex_Type.__name__ = "Unsigned32"
_CIsnsClntServerIndex_Object = MibTableColumn
cIsnsClntServerIndex = _CIsnsClntServerIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 372, 1, 1, 1, 1, 2),
    _CIsnsClntServerIndex_Type()
)
cIsnsClntServerIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cIsnsClntServerIndex.setStatus("current")
if mibBuilder.loadTexts:
    cIsnsClntServerIndex.setDescription("An arbitrary integer value, which identifies an iSNS server for this profile.")
_CIsnsClntServerProfileAddrType_Type = InetAddressType
_CIsnsClntServerProfileAddrType_Object = MibTableColumn
cIsnsClntServerProfileAddrType = _CIsnsClntServerProfileAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 372, 1, 1, 1, 1, 3),
    _CIsnsClntServerProfileAddrType_Type()
)
cIsnsClntServerProfileAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cIsnsClntServerProfileAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cIsnsClntServerProfileAddrType.setDescription("The address type of the iSNS server.")
_CIsnsClntServerProfileAddr_Type = InetAddress
_CIsnsClntServerProfileAddr_Object = MibTableColumn
cIsnsClntServerProfileAddr = _CIsnsClntServerProfileAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 372, 1, 1, 1, 1, 4),
    _CIsnsClntServerProfileAddr_Type()
)
cIsnsClntServerProfileAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cIsnsClntServerProfileAddr.setStatus("current")
if mibBuilder.loadTexts:
    cIsnsClntServerProfileAddr.setDescription("The address of the iSNS server.")


class _CIsnsClntServerProfilePort_Type(CiscoPort):
    """Custom type cIsnsClntServerProfilePort based on CiscoPort"""
    defaultValue = 3205


_CIsnsClntServerProfilePort_Type.__name__ = "CiscoPort"
_CIsnsClntServerProfilePort_Object = MibTableColumn
cIsnsClntServerProfilePort = _CIsnsClntServerProfilePort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 372, 1, 1, 1, 1, 5),
    _CIsnsClntServerProfilePort_Type()
)
cIsnsClntServerProfilePort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cIsnsClntServerProfilePort.setStatus("current")
if mibBuilder.loadTexts:
    cIsnsClntServerProfilePort.setDescription("The port of the iSNS server.")
_CIsnsClntServerProfileStatus_Type = RowStatus
_CIsnsClntServerProfileStatus_Object = MibTableColumn
cIsnsClntServerProfileStatus = _CIsnsClntServerProfileStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 372, 1, 1, 1, 1, 6),
    _CIsnsClntServerProfileStatus_Type()
)
cIsnsClntServerProfileStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cIsnsClntServerProfileStatus.setStatus("current")
if mibBuilder.loadTexts:
    cIsnsClntServerProfileStatus.setDescription("Status of this row.")
_CiscoIsnsClientMIBConformance_ObjectIdentity = ObjectIdentity
ciscoIsnsClientMIBConformance = _CiscoIsnsClientMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 372, 2)
)
_CiscoiIsnsClientMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoiIsnsClientMIBCompliances = _CiscoiIsnsClientMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 372, 2, 1)
)
_CiscoIsnsClientMIBGroups_ObjectIdentity = ObjectIdentity
ciscoIsnsClientMIBGroups = _CiscoIsnsClientMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 372, 2, 2)
)

# Managed Objects groups

cIsnsServerConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 372, 2, 2, 1)
)
cIsnsServerConfigGroup.setObjects(
      *(("CISCO-ISNS-CLIENT-MIB", "cIsnsClntServerProfileAddrType"),
        ("CISCO-ISNS-CLIENT-MIB", "cIsnsClntServerProfileAddr"),
        ("CISCO-ISNS-CLIENT-MIB", "cIsnsClntServerProfilePort"),
        ("CISCO-ISNS-CLIENT-MIB", "cIsnsClntServerProfileStatus"))
)
if mibBuilder.loadTexts:
    cIsnsServerConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cIsnsServerConfigGroup.setDescription("A collection of objects for iSNS server configuration.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoIsnsClientMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 372, 2, 1, 1)
)
ciscoIsnsClientMIBCompliance.setObjects(
    ("CISCO-ISNS-CLIENT-MIB", "cIsnsServerConfigGroup")
)
if mibBuilder.loadTexts:
    ciscoIsnsClientMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoIsnsClientMIBCompliance.setDescription("The compliance statement for entities which implement the CISCO-ISNS-CLIENT-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ISNS-CLIENT-MIB",
    **{"ciscoIsnsClientMIB": ciscoIsnsClientMIB,
       "ciscoIsnsClientMIBNotifications": ciscoIsnsClientMIBNotifications,
       "ciscoIsnsClientMIBMIBObjects": ciscoIsnsClientMIBMIBObjects,
       "cIsnsClientConfig": cIsnsClientConfig,
       "cIsnsClntServerProfileTable": cIsnsClntServerProfileTable,
       "cIsnsClntServerProfileEntry": cIsnsClntServerProfileEntry,
       "cIsnsClntServerProfileName": cIsnsClntServerProfileName,
       "cIsnsClntServerIndex": cIsnsClntServerIndex,
       "cIsnsClntServerProfileAddrType": cIsnsClntServerProfileAddrType,
       "cIsnsClntServerProfileAddr": cIsnsClntServerProfileAddr,
       "cIsnsClntServerProfilePort": cIsnsClntServerProfilePort,
       "cIsnsClntServerProfileStatus": cIsnsClntServerProfileStatus,
       "ciscoIsnsClientMIBConformance": ciscoIsnsClientMIBConformance,
       "ciscoiIsnsClientMIBCompliances": ciscoiIsnsClientMIBCompliances,
       "ciscoIsnsClientMIBCompliance": ciscoIsnsClientMIBCompliance,
       "ciscoIsnsClientMIBGroups": ciscoIsnsClientMIBGroups,
       "cIsnsServerConfigGroup": cIsnsServerConfigGroup}
)
