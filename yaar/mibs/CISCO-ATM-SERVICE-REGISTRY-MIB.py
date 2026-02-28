# SNMP MIB module (CISCO-ATM-SERVICE-REGISTRY-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ATM-SERVICE-REGISTRY-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:06:23 2026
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

ciscoAtmServiceRegistryMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 50)
)
if mibBuilder.loadTexts:
    ciscoAtmServiceRegistryMIB.setRevisions(
        ("1996-02-04 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoAtmServiceRegistryMIB.setLastUpdated("9602210000Z")
if mibBuilder.loadTexts:
    ciscoAtmServiceRegistryMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoAtmServiceRegistryMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134-1706 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoAtmServiceRegistryMIB.setDescription("A MIB module to allow an NMS to monitor and configure the information which an ATM switch makes available via the ILMI's Service Registry Table.")


# Types definitions


# TEXTUAL-CONVENTIONS



class AtmAddr(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(8, 8),
        ValueSizeConstraint(13, 13),
        ValueSizeConstraint(20, 20),
    )

    if mibBuilder.loadTexts:
        description = "The ATM address used by the network entity. The address types are: no address (0 octets), E.164 (8 octets), network prefix (13 octets), and NSAP (20 octets). Note: The E.164 address is encoded in BCD format."


class InterfaceIndexOrZero(TextualConvention, Integer32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )

    if mibBuilder.loadTexts:
        description = "Either the value 0, or the ifIndex value of an ATM Interface."


# MIB Managed Objects in the order of their OIDs

_CiscoAtmServiceRegistryMIBObjects_ObjectIdentity = ObjectIdentity
ciscoAtmServiceRegistryMIBObjects = _CiscoAtmServiceRegistryMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 50, 1)
)
_AsrSrvcRegTable_Object = MibTable
asrSrvcRegTable = _AsrSrvcRegTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 50, 1, 1)
)
if mibBuilder.loadTexts:
    asrSrvcRegTable.setStatus("current")
if mibBuilder.loadTexts:
    asrSrvcRegTable.setDescription("The table implemented by an ATM switch to allow monitoring and control of the ATM addresses of registered services which it makes avaiable to ATM end-systems via the ILMI across its UNIs.")
_AsrSrvcRegEntry_Object = MibTableRow
asrSrvcRegEntry = _AsrSrvcRegEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 50, 1, 1, 1)
)
asrSrvcRegEntry.setIndexNames(
    (0, "CISCO-ATM-SERVICE-REGISTRY-MIB", "asrSrvcRegPort"),
    (0, "CISCO-ATM-SERVICE-REGISTRY-MIB", "asrSrvcRegServiceID"),
    (0, "CISCO-ATM-SERVICE-REGISTRY-MIB", "asrSrvcRegAddressIndex"),
)
if mibBuilder.loadTexts:
    asrSrvcRegEntry.setStatus("current")
if mibBuilder.loadTexts:
    asrSrvcRegEntry.setDescription("Information about a single service provider that is to be made available to the user-side of one or more ATM UNIs. An entry, for which asrSrvcRegPort has a non-zero value, is a specific assignment to that UNI; an entry for which asrSrvcRegPort is zero applies to all UNIs for which this table contains no specific assignments.")
_AsrSrvcRegPort_Type = InterfaceIndexOrZero
_AsrSrvcRegPort_Object = MibTableColumn
asrSrvcRegPort = _AsrSrvcRegPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 50, 1, 1, 1, 1),
    _AsrSrvcRegPort_Type()
)
asrSrvcRegPort.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    asrSrvcRegPort.setStatus("current")
if mibBuilder.loadTexts:
    asrSrvcRegPort.setDescription("Either the value 0, or the ifIndex value of an the ATM Interface. A row for which this object has a non-zero value is a specific assignment to that UNI; a row for which this object is zero applies to all UNIs for which this table contains no specific assignments. Some switches may only support this object with the value of zero.")
_AsrSrvcRegServiceID_Type = ObjectIdentifier
_AsrSrvcRegServiceID_Object = MibTableColumn
asrSrvcRegServiceID = _AsrSrvcRegServiceID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 50, 1, 1, 1, 2),
    _AsrSrvcRegServiceID_Type()
)
asrSrvcRegServiceID.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    asrSrvcRegServiceID.setStatus("current")
if mibBuilder.loadTexts:
    asrSrvcRegServiceID.setDescription("The service identifier which uniquely identifies the type of service at the address given by the corresponding value of asrSrvcRegATMAddress. Specific values for this identifier are defined in the ILMI specification (e.g., asrSrvcRegLecs) or elsewhere.")
_AsrSrvcRegATMAddress_Type = AtmAddr
_AsrSrvcRegATMAddress_Object = MibTableColumn
asrSrvcRegATMAddress = _AsrSrvcRegATMAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 50, 1, 1, 1, 3),
    _AsrSrvcRegATMAddress_Type()
)
asrSrvcRegATMAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    asrSrvcRegATMAddress.setStatus("current")
if mibBuilder.loadTexts:
    asrSrvcRegATMAddress.setDescription("An ATM address to which the ATM end-system on this UNI can attempt to establish a connection for the service.")
_AsrSrvcRegAddressIndex_Type = Integer32
_AsrSrvcRegAddressIndex_Object = MibTableColumn
asrSrvcRegAddressIndex = _AsrSrvcRegAddressIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 50, 1, 1, 1, 4),
    _AsrSrvcRegAddressIndex_Type()
)
asrSrvcRegAddressIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    asrSrvcRegAddressIndex.setStatus("current")
if mibBuilder.loadTexts:
    asrSrvcRegAddressIndex.setDescription("An arbitrary integer to differentiate multiple rows containing different ATM addresses for the same service on the same UNI.")
_AsrSrvcRegParm1_Type = OctetString
_AsrSrvcRegParm1_Object = MibTableColumn
asrSrvcRegParm1 = _AsrSrvcRegParm1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 50, 1, 1, 1, 5),
    _AsrSrvcRegParm1_Type()
)
asrSrvcRegParm1.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    asrSrvcRegParm1.setStatus("current")
if mibBuilder.loadTexts:
    asrSrvcRegParm1.setDescription("An octet string used according to the value of asrSrvcRegServiceID.")
_AsrSrvcRegRowStatus_Type = RowStatus
_AsrSrvcRegRowStatus_Object = MibTableColumn
asrSrvcRegRowStatus = _AsrSrvcRegRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 50, 1, 1, 1, 6),
    _AsrSrvcRegRowStatus_Type()
)
asrSrvcRegRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    asrSrvcRegRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    asrSrvcRegRowStatus.setDescription("The status of this row. No object in the row can be modified while the value of this object is 'active'.")
_AsrSrvcRegMIBConformance_ObjectIdentity = ObjectIdentity
asrSrvcRegMIBConformance = _AsrSrvcRegMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 50, 3)
)
_AsrSrvcRegMIBCompliances_ObjectIdentity = ObjectIdentity
asrSrvcRegMIBCompliances = _AsrSrvcRegMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 50, 3, 1)
)
_AsrSrvcRegMIBGroups_ObjectIdentity = ObjectIdentity
asrSrvcRegMIBGroups = _AsrSrvcRegMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 50, 3, 2)
)

# Managed Objects groups

asrSrvcRegMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 50, 3, 2, 1)
)
asrSrvcRegMIBGroup.setObjects(
      *(("CISCO-ATM-SERVICE-REGISTRY-MIB", "asrSrvcRegATMAddress"),
        ("CISCO-ATM-SERVICE-REGISTRY-MIB", "asrSrvcRegParm1"),
        ("CISCO-ATM-SERVICE-REGISTRY-MIB", "asrSrvcRegRowStatus"))
)
if mibBuilder.loadTexts:
    asrSrvcRegMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    asrSrvcRegMIBGroup.setDescription("A collection of objects providing monitoring and control of ATM addresses of services which an ATM switch is to make available via the ILMI.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

asrSrvcRegMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 50, 3, 1, 1)
)
asrSrvcRegMIBCompliance.setObjects(
    ("CISCO-ATM-SERVICE-REGISTRY-MIB", "asrSrvcRegMIBGroup")
)
if mibBuilder.loadTexts:
    asrSrvcRegMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    asrSrvcRegMIBCompliance.setDescription("The compliance statement for ATM switches which implement the Cisco Service Registry MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ATM-SERVICE-REGISTRY-MIB",
    **{"AtmAddr": AtmAddr,
       "InterfaceIndexOrZero": InterfaceIndexOrZero,
       "ciscoAtmServiceRegistryMIB": ciscoAtmServiceRegistryMIB,
       "ciscoAtmServiceRegistryMIBObjects": ciscoAtmServiceRegistryMIBObjects,
       "asrSrvcRegTable": asrSrvcRegTable,
       "asrSrvcRegEntry": asrSrvcRegEntry,
       "asrSrvcRegPort": asrSrvcRegPort,
       "asrSrvcRegServiceID": asrSrvcRegServiceID,
       "asrSrvcRegATMAddress": asrSrvcRegATMAddress,
       "asrSrvcRegAddressIndex": asrSrvcRegAddressIndex,
       "asrSrvcRegParm1": asrSrvcRegParm1,
       "asrSrvcRegRowStatus": asrSrvcRegRowStatus,
       "asrSrvcRegMIBConformance": asrSrvcRegMIBConformance,
       "asrSrvcRegMIBCompliances": asrSrvcRegMIBCompliances,
       "asrSrvcRegMIBCompliance": asrSrvcRegMIBCompliance,
       "asrSrvcRegMIBGroups": asrSrvcRegMIBGroups,
       "asrSrvcRegMIBGroup": asrSrvcRegMIBGroup}
)
