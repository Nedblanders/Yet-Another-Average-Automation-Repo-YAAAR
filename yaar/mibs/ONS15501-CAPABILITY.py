# SNMP MIB module (ONS15501-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\ONS15501-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:36:21 2026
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

(synchronous,) = mibBuilder.importSymbols(
    "ONS15501-MIB",
    "synchronous")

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

ons15501MIBCapabilities = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 1869, 15, 11)
)
if mibBuilder.loadTexts:
    ons15501MIBCapabilities.setRevisions(
        ("2002-10-15 18:00",)
    )
if mibBuilder.loadTexts:
    ons15501MIBCapabilities.setLastUpdated("200210151800Z")
if mibBuilder.loadTexts:
    ons15501MIBCapabilities.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ons15501MIBCapabilities.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-dwdm@cisco.com")
if mibBuilder.loadTexts:
    ons15501MIBCapabilities.setDescription("The MIB capability definition for ONS-15501 Optical Amplifier.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_SynEmbLxCapability_ObjectIdentity = ObjectIdentity
synEmbLxCapability = _SynEmbLxCapability_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 1869, 15)
)

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ons15501CapOld = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 1869, 15, 11, 1)
)
if mibBuilder.loadTexts:
    ons15501CapOld.setProductRelease("Release 3.0 of ONS15501 software.")
if mibBuilder.loadTexts:
    ons15501CapOld.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ons15501CapOld.setDescription("The agent capability for ONS15501 release 3.0. The entity MIB is modeled as a single chassis containing 2 ports (input /output) and a power supply units. None of the parts are Field Replaceable Units (FRU). Main purpose of supporting the Entity MIB is for proper notification correlation.")

ons15501CapDC = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 1869, 15, 11, 2)
)
if mibBuilder.loadTexts:
    ons15501CapDC.setProductRelease("DC series of ONS15501, Release 4.0")
if mibBuilder.loadTexts:
    ons15501CapDC.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ons15501CapDC.setDescription("The agent capability for ONS15501 release 4.0 for DC series. The entity MIB is modeled as a single chassis containing 2 ports (input /output) and two power supply units. None of the parts are FRU. Main purpose of supporting the Entity MIB is for proper notification correlation.")

ons15501CapAC = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 1869, 15, 11, 3)
)
if mibBuilder.loadTexts:
    ons15501CapAC.setProductRelease("AC series of ONS15501, Release 4.0")
if mibBuilder.loadTexts:
    ons15501CapAC.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ons15501CapAC.setDescription("The agent capability for ONS15501 release 4.0 for AC series. The entity MIB is modeled as a single chassis containing 2 ports (input /output) and two power supply units. None of the parts are FRU. Main purpose of supporting the Entity MIB is for proper notification correlation.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "ONS15501-CAPABILITY",
    **{"synEmbLxCapability": synEmbLxCapability,
       "ons15501MIBCapabilities": ons15501MIBCapabilities,
       "ons15501CapOld": ons15501CapOld,
       "ons15501CapDC": ons15501CapDC,
       "ons15501CapAC": ons15501CapAC}
)
