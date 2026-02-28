# SNMP MIB module (CISCO-BGP-POLICY-ACCOUNTING-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-BGP-POLICY-ACCOUNTING-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:07:05 2026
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

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoBgpPolAcctMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 148)
)
if mibBuilder.loadTexts:
    ciscoBgpPolAcctMIB.setRevisions(
        ("2002-07-26 00:00",
         "1999-12-17 00:00")
    )
if mibBuilder.loadTexts:
    ciscoBgpPolAcctMIB.setLastUpdated("200207260000Z")
if mibBuilder.loadTexts:
    ciscoBgpPolAcctMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoBgpPolAcctMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoBgpPolAcctMIB.setDescription("BGP policy based accounting information")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoBgpPolAcctMIBObjects_ObjectIdentity = ObjectIdentity
ciscoBgpPolAcctMIBObjects = _CiscoBgpPolAcctMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 148, 1)
)
_CbpAcctTable_Object = MibTable
cbpAcctTable = _CbpAcctTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 148, 1, 1)
)
if mibBuilder.loadTexts:
    cbpAcctTable.setStatus("current")
if mibBuilder.loadTexts:
    cbpAcctTable.setDescription("The cbpAcctTable provides statistics about ingress and egress traffic on an interface. This data could be used for purposes like billing.")
_CbpAcctEntry_Object = MibTableRow
cbpAcctEntry = _CbpAcctEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 148, 1, 1, 1)
)
cbpAcctEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-BGP-POLICY-ACCOUNTING-MIB", "cbpAcctTrafficIndex"),
)
if mibBuilder.loadTexts:
    cbpAcctEntry.setStatus("current")
if mibBuilder.loadTexts:
    cbpAcctEntry.setDescription("Each cbpAcctEntry provides statistics for traffic of interest on an ingress and/or egress interfaces. The traffic of interest may be used for purposes like billing, and is referred to from here on in the MIB by the term 'traffic-type', which corresponds to cbpAcctTrafficIndex. Traffic-types are configured by the user on a per interface basis. The statistics include ingress packet counts, ingress octet counts, egress packet counts and egress octet counts. Entries are created when traffic-type is configured on an interface. Entries are deleted automatically when the user removes the corresponding traffic-type configuration from an interface.")


class _CbpAcctTrafficIndex_Type(Integer32):
    """Custom type cbpAcctTrafficIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CbpAcctTrafficIndex_Type.__name__ = "Integer32"
_CbpAcctTrafficIndex_Object = MibTableColumn
cbpAcctTrafficIndex = _CbpAcctTrafficIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 148, 1, 1, 1, 1),
    _CbpAcctTrafficIndex_Type()
)
cbpAcctTrafficIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cbpAcctTrafficIndex.setStatus("current")
if mibBuilder.loadTexts:
    cbpAcctTrafficIndex.setDescription("An integer value greater than 0, that uniquely identifies a traffic-type. The traffic-type has no intrinsic meaning. It just means the traffic coming into an interface can be differentiated into different types. It is up to the user to give meaning to and configure the various traffic-types on an interface.")
_CbpAcctInPacketCount_Type = Counter64
_CbpAcctInPacketCount_Object = MibTableColumn
cbpAcctInPacketCount = _CbpAcctInPacketCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 148, 1, 1, 1, 2),
    _CbpAcctInPacketCount_Type()
)
cbpAcctInPacketCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cbpAcctInPacketCount.setStatus("current")
if mibBuilder.loadTexts:
    cbpAcctInPacketCount.setDescription("The total number of packets received for a particular traffic-type on an interface.")
_CbpAcctInOctetCount_Type = Counter64
_CbpAcctInOctetCount_Object = MibTableColumn
cbpAcctInOctetCount = _CbpAcctInOctetCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 148, 1, 1, 1, 3),
    _CbpAcctInOctetCount_Type()
)
cbpAcctInOctetCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cbpAcctInOctetCount.setStatus("current")
if mibBuilder.loadTexts:
    cbpAcctInOctetCount.setDescription("The total number of octets received for a particular traffic-type on an interface.")
_CbpAcctOutPacketCount_Type = Counter64
_CbpAcctOutPacketCount_Object = MibTableColumn
cbpAcctOutPacketCount = _CbpAcctOutPacketCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 148, 1, 1, 1, 4),
    _CbpAcctOutPacketCount_Type()
)
cbpAcctOutPacketCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cbpAcctOutPacketCount.setStatus("current")
if mibBuilder.loadTexts:
    cbpAcctOutPacketCount.setDescription("The total number of packets transmitted for a particular traffic-type on an interface.")
_CbpAcctOutOctetCount_Type = Counter64
_CbpAcctOutOctetCount_Object = MibTableColumn
cbpAcctOutOctetCount = _CbpAcctOutOctetCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 148, 1, 1, 1, 5),
    _CbpAcctOutOctetCount_Type()
)
cbpAcctOutOctetCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cbpAcctOutOctetCount.setStatus("current")
if mibBuilder.loadTexts:
    cbpAcctOutOctetCount.setDescription("The total number of octets transmitted for a particular traffic-type on an interface.")
_CiscoBgpPolAcctMIBConformance_ObjectIdentity = ObjectIdentity
ciscoBgpPolAcctMIBConformance = _CiscoBgpPolAcctMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 148, 3)
)
_CiscoBgpPolAcctMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoBgpPolAcctMIBCompliances = _CiscoBgpPolAcctMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 148, 3, 1)
)
_CiscoBgpPolAcctMIBGroups_ObjectIdentity = ObjectIdentity
ciscoBgpPolAcctMIBGroups = _CiscoBgpPolAcctMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 148, 3, 2)
)

# Managed Objects groups

cbpAcctTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 148, 3, 2, 1)
)
cbpAcctTableGroup.setObjects(
      *(("CISCO-BGP-POLICY-ACCOUNTING-MIB", "cbpAcctTrafficIndex"),
        ("CISCO-BGP-POLICY-ACCOUNTING-MIB", "cbpAcctInPacketCount"),
        ("CISCO-BGP-POLICY-ACCOUNTING-MIB", "cbpAcctInOctetCount"))
)
if mibBuilder.loadTexts:
    cbpAcctTableGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cbpAcctTableGroup.setDescription("A collection of objects providing customer traffic related parameters.")

cbpAcctTableGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 148, 3, 2, 2)
)
cbpAcctTableGroupRev1.setObjects(
      *(("CISCO-BGP-POLICY-ACCOUNTING-MIB", "cbpAcctTrafficIndex"),
        ("CISCO-BGP-POLICY-ACCOUNTING-MIB", "cbpAcctInPacketCount"),
        ("CISCO-BGP-POLICY-ACCOUNTING-MIB", "cbpAcctInOctetCount"),
        ("CISCO-BGP-POLICY-ACCOUNTING-MIB", "cbpAcctOutPacketCount"),
        ("CISCO-BGP-POLICY-ACCOUNTING-MIB", "cbpAcctOutOctetCount"))
)
if mibBuilder.loadTexts:
    cbpAcctTableGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cbpAcctTableGroupRev1.setDescription("A collection of objects providing customer traffic related parameters.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoBgpPolAcctMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 148, 3, 1, 1)
)
ciscoBgpPolAcctMIBCompliance.setObjects(
    ("CISCO-BGP-POLICY-ACCOUNTING-MIB", "cbpAcctTableGroup")
)
if mibBuilder.loadTexts:
    ciscoBgpPolAcctMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoBgpPolAcctMIBCompliance.setDescription("The compliance statement for entities which implement this Cisco BGP-Policy Traffic Accounting MIB.")

ciscoBgpPolAcctMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 148, 3, 1, 2)
)
ciscoBgpPolAcctMIBComplianceRev1.setObjects(
    ("CISCO-BGP-POLICY-ACCOUNTING-MIB", "cbpAcctTableGroupRev1")
)
if mibBuilder.loadTexts:
    ciscoBgpPolAcctMIBComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoBgpPolAcctMIBComplianceRev1.setDescription("The compliance statement for entities which implement this Cisco BGP-Policy Traffic Accounting MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-BGP-POLICY-ACCOUNTING-MIB",
    **{"ciscoBgpPolAcctMIB": ciscoBgpPolAcctMIB,
       "ciscoBgpPolAcctMIBObjects": ciscoBgpPolAcctMIBObjects,
       "cbpAcctTable": cbpAcctTable,
       "cbpAcctEntry": cbpAcctEntry,
       "cbpAcctTrafficIndex": cbpAcctTrafficIndex,
       "cbpAcctInPacketCount": cbpAcctInPacketCount,
       "cbpAcctInOctetCount": cbpAcctInOctetCount,
       "cbpAcctOutPacketCount": cbpAcctOutPacketCount,
       "cbpAcctOutOctetCount": cbpAcctOutOctetCount,
       "ciscoBgpPolAcctMIBConformance": ciscoBgpPolAcctMIBConformance,
       "ciscoBgpPolAcctMIBCompliances": ciscoBgpPolAcctMIBCompliances,
       "ciscoBgpPolAcctMIBCompliance": ciscoBgpPolAcctMIBCompliance,
       "ciscoBgpPolAcctMIBComplianceRev1": ciscoBgpPolAcctMIBComplianceRev1,
       "ciscoBgpPolAcctMIBGroups": ciscoBgpPolAcctMIBGroups,
       "cbpAcctTableGroup": cbpAcctTableGroup,
       "cbpAcctTableGroupRev1": cbpAcctTableGroupRev1}
)
