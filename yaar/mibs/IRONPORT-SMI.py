# SNMP MIB module (IRONPORT-SMI) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\IRONPORT-SMI.txt
# Produced by pysmi-1.6.2 at Wed Jan  7 18:04:22 2026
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

(ModuleCompliance,
 NotificationGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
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
 enterprises,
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
    "enterprises",
    "iso")

(DisplayString,
 PhysAddress,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ironPort = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 15497)
)
if mibBuilder.loadTexts:
    ironPort.setRevisions(
        ("2011-05-02 16:00",
         "2005-06-17 00:00")
    )
if mibBuilder.loadTexts:
    ironPort.setLastUpdated("201105021600Z")
if mibBuilder.loadTexts:
    ironPort.setOrganization("IronPort Systems")
if mibBuilder.loadTexts:
    ironPort.setContactInfo(" Cisco IronPort Email and Web Security Customer Service Postal: 950 Elm Avenue San Bruno, CA 94066 USA Tel: +1 (650) 989-6533 E-mail: customercare@ironport.com")
if mibBuilder.loadTexts:
    ironPort.setDescription("Top-level infrastructure of the Cisco IronPort project enterprise MIB tree.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_AsyncOSAppliances_ObjectIdentity = ObjectIdentity
asyncOSAppliances = _AsyncOSAppliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 15497, 1)
)
_AsyncOSMail_ObjectIdentity = ObjectIdentity
asyncOSMail = _AsyncOSMail_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 15497, 1, 1)
)

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "IRONPORT-SMI",
    **{"ironPort": ironPort,
       "asyncOSAppliances": asyncOSAppliances,
       "asyncOSMail": asyncOSMail}
)
