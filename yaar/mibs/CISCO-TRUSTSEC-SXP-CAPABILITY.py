# SNMP MIB module (CISCO-TRUSTSEC-SXP-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-TRUSTSEC-SXP-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:10:27 2026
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

(ciscoAgentCapability,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoAgentCapability")

(CiscoVrfName,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoVrfName")

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

(AgentCapabilities,
 ModuleCompliance,
 NotificationGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "AgentCapabilities",
    "ModuleCompliance",
    "NotificationGroup")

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

ciscoTrustSecSxpCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 591)
)
if mibBuilder.loadTexts:
    ciscoTrustSecSxpCapability.setRevisions(
        ("2012-09-07 00:00",
         "2012-04-10 00:00",
         "2011-09-28 00:00",
         "2011-03-23 00:00",
         "2010-11-03 00:00",
         "2010-03-25 00:00")
    )
if mibBuilder.loadTexts:
    ciscoTrustSecSxpCapability.setLastUpdated("201209070000Z")
if mibBuilder.loadTexts:
    ciscoTrustSecSxpCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoTrustSecSxpCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-san@cisco.com, cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoTrustSecSxpCapability.setDescription("The capabilities description of CISCO-TRUSTSEC-SXP-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoTrustSecSxpCapV12R0233SXI4PCat6k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 591, 1)
)
if mibBuilder.loadTexts:
    ciscoTrustSecSxpCapV12R0233SXI4PCat6k.setProductRelease("""\
Cisco IOS 12.2(33)SXI4 on Catalyst 6000/6500
                     series devices.""")
if mibBuilder.loadTexts:
    ciscoTrustSecSxpCapV12R0233SXI4PCat6k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoTrustSecSxpCapV12R0233SXI4PCat6k.setDescription("CISCO-TRUSTSEC-SXP-MIB capabilities.")

ciscoTrustSecSxpCapV12R0250SYPCat6k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 591, 2)
)
if mibBuilder.loadTexts:
    ciscoTrustSecSxpCapV12R0250SYPCat6k.setProductRelease("""\
Cisco IOS 12.2(50)SY on Catalyst 6000/6500
                     series devices.""")
if mibBuilder.loadTexts:
    ciscoTrustSecSxpCapV12R0250SYPCat6k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoTrustSecSxpCapV12R0250SYPCat6k.setDescription("CISCO-TRUSTSEC-SXP-MIB capabilities.")

ciscoTrustSecSxpCapV12R0233SXJPCat6k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 591, 3)
)
if mibBuilder.loadTexts:
    ciscoTrustSecSxpCapV12R0233SXJPCat6k.setProductRelease("""\
Cisco IOS 12.2(33)SXJ on Catalyst 6000/6500
                     series devices.""")
if mibBuilder.loadTexts:
    ciscoTrustSecSxpCapV12R0233SXJPCat6k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoTrustSecSxpCapV12R0233SXJPCat6k.setDescription("CISCO-TRUSTSEC-SXP-MIB capabilities.")

ciscoTrustSecSxpCapV15R0001SYPCat6k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 591, 4)
)
if mibBuilder.loadTexts:
    ciscoTrustSecSxpCapV15R0001SYPCat6k.setProductRelease("""\
Cisco IOS 15.0(1)SY on Catalyst 6000/6500
                     series devices.""")
if mibBuilder.loadTexts:
    ciscoTrustSecSxpCapV15R0001SYPCat6k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoTrustSecSxpCapV15R0001SYPCat6k.setDescription("CISCO-TRUSTSEC-SXP-MIB capabilities.")

ciscoTrustSecSxpCapV15R0101SGPCat4k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 591, 5)
)
if mibBuilder.loadTexts:
    ciscoTrustSecSxpCapV15R0101SGPCat4k.setProductRelease("Cisco IOS 15.1(1)SG on Cat4K family switches.")
if mibBuilder.loadTexts:
    ciscoTrustSecSxpCapV15R0101SGPCat4k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoTrustSecSxpCapV15R0101SGPCat4k.setDescription("CISCO-TRUSTSEC-SXP-MIB capabilities.")

ciscoTrustSecSxpCapV15R0101SYPCat6k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 591, 6)
)
if mibBuilder.loadTexts:
    ciscoTrustSecSxpCapV15R0101SYPCat6k.setProductRelease("""\
Cisco IOS 15.1(1)SY on Catalyst 6000/6500
                     series devices.""")
if mibBuilder.loadTexts:
    ciscoTrustSecSxpCapV15R0101SYPCat6k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoTrustSecSxpCapV15R0101SYPCat6k.setDescription("CISCO-TRUSTSEC-SXP-MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-TRUSTSEC-SXP-CAPABILITY",
    **{"ciscoTrustSecSxpCapability": ciscoTrustSecSxpCapability,
       "ciscoTrustSecSxpCapV12R0233SXI4PCat6k": ciscoTrustSecSxpCapV12R0233SXI4PCat6k,
       "ciscoTrustSecSxpCapV12R0250SYPCat6k": ciscoTrustSecSxpCapV12R0250SYPCat6k,
       "ciscoTrustSecSxpCapV12R0233SXJPCat6k": ciscoTrustSecSxpCapV12R0233SXJPCat6k,
       "ciscoTrustSecSxpCapV15R0001SYPCat6k": ciscoTrustSecSxpCapV15R0001SYPCat6k,
       "ciscoTrustSecSxpCapV15R0101SGPCat4k": ciscoTrustSecSxpCapV15R0101SGPCat4k,
       "ciscoTrustSecSxpCapV15R0101SYPCat6k": ciscoTrustSecSxpCapV15R0101SYPCat6k}
)
