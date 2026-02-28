# SNMP MIB module (CISCO-RS-232-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-RS-232-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:00:46 2026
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

ciscoRS232Capability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 115)
)
if mibBuilder.loadTexts:
    ciscoRS232Capability.setRevisions(
        ("2002-05-16 00:00",
         "1994-08-18 00:00")
    )
if mibBuilder.loadTexts:
    ciscoRS232Capability.setLastUpdated("200205160000Z")
if mibBuilder.loadTexts:
    ciscoRS232Capability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoRS232Capability.setContactInfo(" Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoRS232Capability.setDescription("Agent capabilities for RS-232-MIB")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoRS232CapabilityV10R02 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 115, 1)
)
if mibBuilder.loadTexts:
    ciscoRS232CapabilityV10R02.setProductRelease("Cisco IOS 10.2")
if mibBuilder.loadTexts:
    ciscoRS232CapabilityV10R02.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoRS232CapabilityV10R02.setDescription("IOS 10.2 rs232 mib capabilities")

ciscoRS232CapabilityV2R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 115, 2)
)
if mibBuilder.loadTexts:
    ciscoRS232CapabilityV2R00.setProductRelease("""\
MGX8850 Release 2.0,
                BPX SES Release 1.00""")
if mibBuilder.loadTexts:
    ciscoRS232CapabilityV2R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoRS232CapabilityV2R00.setDescription("MGX8850 and BPX SES RS-232-MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-RS-232-CAPABILITY",
    **{"ciscoRS232Capability": ciscoRS232Capability,
       "ciscoRS232CapabilityV10R02": ciscoRS232CapabilityV10R02,
       "ciscoRS232CapabilityV2R00": ciscoRS232CapabilityV2R00}
)
