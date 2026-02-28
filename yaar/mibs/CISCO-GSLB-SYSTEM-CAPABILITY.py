# SNMP MIB module (CISCO-GSLB-SYSTEM-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-GSLB-SYSTEM-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:30:19 2026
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

ciscoGslbSystemCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 534)
)
if mibBuilder.loadTexts:
    ciscoGslbSystemCapability.setRevisions(
        ("2011-09-14 00:00",
         "2008-09-15 00:00",
         "2007-02-23 00:00")
    )
if mibBuilder.loadTexts:
    ciscoGslbSystemCapability.setLastUpdated("201109140000Z")
if mibBuilder.loadTexts:
    ciscoGslbSystemCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoGslbSystemCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-slb@cisco.com")
if mibBuilder.loadTexts:
    ciscoGslbSystemCapability.setDescription("The capabilities description of CISCO-GSLB-SYSTEM-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoGslbSystemCapabilityV02R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 534, 1)
)
if mibBuilder.loadTexts:
    ciscoGslbSystemCapabilityV02R00.setProductRelease("GSS 2.0")
if mibBuilder.loadTexts:
    ciscoGslbSystemCapabilityV02R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoGslbSystemCapabilityV02R00.setDescription("GSS 2.0 Cisco GSLB SYSTEM MIB capabilities")

ciscoGslbSystemCapabilityV03R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 534, 2)
)
if mibBuilder.loadTexts:
    ciscoGslbSystemCapabilityV03R00.setProductRelease("Global Site Selector(GSS) 3.0")
if mibBuilder.loadTexts:
    ciscoGslbSystemCapabilityV03R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoGslbSystemCapabilityV03R00.setDescription("GSS 3.0 Cisco GSLB SYSTEM MIB capabilities")

ciscoGslbSystemCapabilityV04R01 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 534, 3)
)
if mibBuilder.loadTexts:
    ciscoGslbSystemCapabilityV04R01.setProductRelease("Global Site Selector(GSS) 4.1.0")
if mibBuilder.loadTexts:
    ciscoGslbSystemCapabilityV04R01.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoGslbSystemCapabilityV04R01.setDescription("GSS 4.1.0 Cisco GSLB SYSTEM MIB capabilities")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-GSLB-SYSTEM-CAPABILITY",
    **{"ciscoGslbSystemCapability": ciscoGslbSystemCapability,
       "ciscoGslbSystemCapabilityV02R00": ciscoGslbSystemCapabilityV02R00,
       "ciscoGslbSystemCapabilityV03R00": ciscoGslbSystemCapabilityV03R00,
       "ciscoGslbSystemCapabilityV04R01": ciscoGslbSystemCapabilityV04R01}
)
