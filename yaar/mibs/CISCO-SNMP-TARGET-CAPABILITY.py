# SNMP MIB module (CISCO-SNMP-TARGET-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SNMP-TARGET-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:04:36 2026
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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoSnmpTargetCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 359)
)
if mibBuilder.loadTexts:
    ciscoSnmpTargetCapability.setRevisions(
        ("2008-07-21 00:00",
         "2007-06-22 00:00",
         "2006-04-11 00:00",
         "2004-07-28 00:00",
         "2003-09-16 00:00")
    )
if mibBuilder.loadTexts:
    ciscoSnmpTargetCapability.setLastUpdated("200807210000Z")
if mibBuilder.loadTexts:
    ciscoSnmpTargetCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoSnmpTargetCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com, cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoSnmpTargetCapability.setDescription("The capabilities description of SNMP-TARGET-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoSnmpTargetCapCatOSV05R0501 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 359, 1)
)
if mibBuilder.loadTexts:
    ciscoSnmpTargetCapCatOSV05R0501.setProductRelease("Cisco CatOS 5.5(1).")
if mibBuilder.loadTexts:
    ciscoSnmpTargetCapCatOSV05R0501.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSnmpTargetCapCatOSV05R0501.setDescription("SNMP-TARGET-MIB capabilities.")

ciscoSnmpTargetCapVISM33 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 359, 2)
)
if mibBuilder.loadTexts:
    ciscoSnmpTargetCapVISM33.setProductRelease("Cisco VISM Release 3.3")
if mibBuilder.loadTexts:
    ciscoSnmpTargetCapVISM33.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSnmpTargetCapVISM33.setDescription("SNMP-TARGET-MIB capabilities.")

ciscoSnmpTargetCapACSWV03R000 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 359, 3)
)
if mibBuilder.loadTexts:
    ciscoSnmpTargetCapACSWV03R000.setProductRelease("ACSW (Application Control Software) 3.0")
if mibBuilder.loadTexts:
    ciscoSnmpTargetCapACSWV03R000.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSnmpTargetCapACSWV03R000.setDescription("SNMP-TARGET-MIB capabilities.")

ciscoSnmpTargetCapc4710aceVA1R700 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 359, 4)
)
if mibBuilder.loadTexts:
    ciscoSnmpTargetCapc4710aceVA1R700.setProductRelease("""\
ACSW (Application Control Software) A1(7)
                     for ACE 4710 Application Control Engine 
                     Appliance.""")
if mibBuilder.loadTexts:
    ciscoSnmpTargetCapc4710aceVA1R700.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSnmpTargetCapc4710aceVA1R700.setDescription("SNMP-TARGET-MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SNMP-TARGET-CAPABILITY",
    **{"ciscoSnmpTargetCapability": ciscoSnmpTargetCapability,
       "ciscoSnmpTargetCapCatOSV05R0501": ciscoSnmpTargetCapCatOSV05R0501,
       "ciscoSnmpTargetCapVISM33": ciscoSnmpTargetCapVISM33,
       "ciscoSnmpTargetCapACSWV03R000": ciscoSnmpTargetCapACSWV03R000,
       "ciscoSnmpTargetCapc4710aceVA1R700": ciscoSnmpTargetCapc4710aceVA1R700}
)
