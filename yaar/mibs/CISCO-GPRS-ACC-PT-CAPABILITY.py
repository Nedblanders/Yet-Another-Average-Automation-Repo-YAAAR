# SNMP MIB module (CISCO-GPRS-ACC-PT-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-GPRS-ACC-PT-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:29:50 2026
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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

cgprsAccPtCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 298)
)
if mibBuilder.loadTexts:
    cgprsAccPtCapability.setRevisions(
        ("2003-04-08 17:50",)
    )
if mibBuilder.loadTexts:
    cgprsAccPtCapability.setLastUpdated("200304081750Z")
if mibBuilder.loadTexts:
    cgprsAccPtCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    cgprsAccPtCapability.setContactInfo(" Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-gprs@cisco.com")
if mibBuilder.loadTexts:
    cgprsAccPtCapability.setDescription("Agent capabilities for CISCO-GPRS-ACC-PT-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

cgprsAccPtCapabilityV12R2M4 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 298, 1)
)
if mibBuilder.loadTexts:
    cgprsAccPtCapabilityV12R2M4.setProductRelease("Cisco IOS 12.2(4)MX & 12.2(8)YY")
if mibBuilder.loadTexts:
    cgprsAccPtCapabilityV12R2M4.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cgprsAccPtCapabilityV12R2M4.setDescription("Cisco GPRS ACCESS POINT MIB capabilities.")

cgprsAccPtCapabilityV12R2M8 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 298, 2)
)
if mibBuilder.loadTexts:
    cgprsAccPtCapabilityV12R2M8.setProductRelease("Cisco IOS 12.2(8)YW")
if mibBuilder.loadTexts:
    cgprsAccPtCapabilityV12R2M8.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cgprsAccPtCapabilityV12R2M8.setDescription("Cisco GPRS ACCESS POINT MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-GPRS-ACC-PT-CAPABILITY",
    **{"cgprsAccPtCapability": cgprsAccPtCapability,
       "cgprsAccPtCapabilityV12R2M4": cgprsAccPtCapabilityV12R2M4,
       "cgprsAccPtCapabilityV12R2M8": cgprsAccPtCapabilityV12R2M8}
)
