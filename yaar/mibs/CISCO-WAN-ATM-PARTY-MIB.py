# SNMP MIB module (CISCO-WAN-ATM-PARTY-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-WAN-ATM-PARTY-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:18:29 2026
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
 RowStatus,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoWanAtmPartyMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 99998)
)
if mibBuilder.loadTexts:
    ciscoWanAtmPartyMIB.setRevisions(
        ("2002-06-17 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoWanAtmPartyMIB.setLastUpdated("200206170000Z")
if mibBuilder.loadTexts:
    ciscoWanAtmPartyMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoWanAtmPartyMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com ")
if mibBuilder.loadTexts:
    ciscoWanAtmPartyMIB.setDescription("A management station can use this MIB to provision, manage or delete one or more 'parties' on an ATM point-to-multipoint Soft PVCC(SPVC) connection. The user must add a root endpoint to the managed system before proceed to add one or more 'parties' to the root. The provision and management of a 'root' endpoint is beyond the scope of this MIB. Please refer to CISCO-WAN-ATM-CONN-MIB.my for the provisioning and management of a 'root' endpoint. This MIB is based on 'ITU-T recommendation Q.2971 (10/95) BROADBAND INTEGRATED SERVICES DIGITAL NETWORK (B-ISDN) - DIGITAL SUBSCRIBER SIGNALLING SYSTEM No. 2 (DSS 2) - USER-NETWORK INTERFACE LAYER 3 SPECIFICATION FOR POINT- TO-MULTIPOINT CALL/CONNECTION CONTROL")


# Types definitions


# TEXTUAL-CONVENTIONS



class WanPartyAdminStatus(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2))
    )

    if mibBuilder.loadTexts:
        description = "Defines 'administrative status' of a 'party'."


class WanPartyOperStatus(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("ok", 1),
          ("fail", 2))
    )

    if mibBuilder.loadTexts:
        description = "Defines 'operational status' of a 'party'."


class WanNsapAtmAddress(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(20, 20),
    )
    fixed_length = 20

    if mibBuilder.loadTexts:
        description = "ATM address used by the managed system. The only address type presently supported is ATM Network Service Access Point (NSAP) addresses (20 octets)."


# MIB Managed Objects in the order of their OIDs

_CiscoWanAtmPartyMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoWanAtmPartyMIBNotifs = _CiscoWanAtmPartyMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 99998, 0)
)
_CiscoWanAtmPartyMIBObjects_ObjectIdentity = ObjectIdentity
ciscoWanAtmPartyMIBObjects = _CiscoWanAtmPartyMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 99998, 1)
)
_CwapConfig_ObjectIdentity = ObjectIdentity
cwapConfig = _CwapConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 99998, 1, 1)
)
_CwapConfigTable_Object = MibTable
cwapConfigTable = _CwapConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99998, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cwapConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cwapConfigTable.setDescription("This table contains mandatory 'party' configuration for all ATM point-to-multipoint Soft Permanent Virtual Channel Connections (SPVC). ")
_CwapConfigEntry_Object = MibTableRow
cwapConfigEntry = _CwapConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99998, 1, 1, 1, 1)
)
cwapConfigEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-WAN-ATM-PARTY-MIB", "cwapRootVpi"),
    (0, "CISCO-WAN-ATM-PARTY-MIB", "cwapRootVci"),
    (0, "CISCO-WAN-ATM-PARTY-MIB", "cwapReference"),
)
if mibBuilder.loadTexts:
    cwapConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwapConfigEntry.setDescription("An entry in the 'cwapConfigTable'. Each entry corresponds to one party of a point-to-multipoint connection. (1) To add an entry, the management application must first provision a 'root' endpoint. (2) While adding an entry, the variables 'cwapNSAPAddress', 'cwapVpi' and 'cwapVci' are mandatory. The 'cwapNSAPAddress', 'csapVpi' and 'cwapVci' are not required to be unique. (3) The row creation will fail if the root endpoint does not exist. (4) The following management operations are permitted on a row when the 'cwapRowStatus' is 'active': a) row deletion. b) toggling of the administrative status of a 'party' via the 'cwapAdminStatus' object. c) triggering a reroute via the 'cwapReroute' object. (5) The table index 'ifIndex' refers to that of the root. The 'ifIndex' identifies an ATM Virtual Interface ('ifType' atmVirtual(149)). ")


class _CwapRootVpi_Type(Integer32):
    """Custom type cwapRootVpi based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4095),
    )


_CwapRootVpi_Type.__name__ = "Integer32"
_CwapRootVpi_Object = MibTableColumn
cwapRootVpi = _CwapRootVpi_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99998, 1, 1, 1, 1, 1),
    _CwapRootVpi_Type()
)
cwapRootVpi.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwapRootVpi.setStatus("current")
if mibBuilder.loadTexts:
    cwapRootVpi.setDescription("This object identifies the Virtual Path Identifier(VPI) of the root endpoint this party is associated with.")


class _CwapRootVci_Type(Integer32):
    """Custom type cwapRootVci based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CwapRootVci_Type.__name__ = "Integer32"
_CwapRootVci_Object = MibTableColumn
cwapRootVci = _CwapRootVci_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99998, 1, 1, 1, 1, 2),
    _CwapRootVci_Type()
)
cwapRootVci.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwapRootVci.setStatus("current")
if mibBuilder.loadTexts:
    cwapRootVci.setDescription("This object identifies the Virtual Channel Identifier (VCI) of the root endpoint this party is associated with.")


class _CwapReference_Type(Integer32):
    """Custom type cwapReference based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CwapReference_Type.__name__ = "Integer32"
_CwapReference_Object = MibTableColumn
cwapReference = _CwapReference_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99998, 1, 1, 1, 1, 3),
    _CwapReference_Type()
)
cwapReference.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwapReference.setStatus("current")
if mibBuilder.loadTexts:
    cwapReference.setDescription("An arbitrary integer which serves to distinguish between the multiple parties attached to a root of a point-to-multipoint SPVC.")
_CwapNSAPAddress_Type = WanNsapAtmAddress
_CwapNSAPAddress_Object = MibTableColumn
cwapNSAPAddress = _CwapNSAPAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99998, 1, 1, 1, 1, 4),
    _CwapNSAPAddress_Type()
)
cwapNSAPAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwapNSAPAddress.setStatus("current")
if mibBuilder.loadTexts:
    cwapNSAPAddress.setDescription("The ATM NSAP address of this party.")


class _CwapVpi_Type(Integer32):
    """Custom type cwapVpi based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4095),
    )


_CwapVpi_Type.__name__ = "Integer32"
_CwapVpi_Object = MibTableColumn
cwapVpi = _CwapVpi_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99998, 1, 1, 1, 1, 5),
    _CwapVpi_Type()
)
cwapVpi.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwapVpi.setStatus("current")
if mibBuilder.loadTexts:
    cwapVpi.setDescription("The VPI value of this party.")


class _CwapVci_Type(Integer32):
    """Custom type cwapVci based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CwapVci_Type.__name__ = "Integer32"
_CwapVci_Object = MibTableColumn
cwapVci = _CwapVci_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99998, 1, 1, 1, 1, 6),
    _CwapVci_Type()
)
cwapVci.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwapVci.setStatus("current")
if mibBuilder.loadTexts:
    cwapVci.setDescription("The VCI value of this party.")


class _CwapReroute_Type(TruthValue):
    """Custom type cwapReroute based on TruthValue"""
    defaultValue = 2


_CwapReroute_Type.__name__ = "TruthValue"
_CwapReroute_Object = MibTableColumn
cwapReroute = _CwapReroute_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99998, 1, 1, 1, 1, 7),
    _CwapReroute_Type()
)
cwapReroute.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwapReroute.setStatus("current")
if mibBuilder.loadTexts:
    cwapReroute.setDescription("The management station uses this object to trigger the re-routing of the party. * Rerouting takes effect, when this object is set to true(1). When set to false(2), no action is taken. * The value 'false' will always be returned on snmp query to this variable. * During reroute operation, the 'cwapOperStatus' will contain the value 'fail'. Upon successful completion of reroute, the 'cwapOperStatus' will change to the value 'ok'. If the reroute operation failed, the 'cwapOperStatus' will stay in 'fail'. The management station should query the 'cwapOperStatus' to decide if a reroute request is successful or not.")


class _CwapAdminStatus_Type(WanPartyAdminStatus):
    """Custom type cwapAdminStatus based on WanPartyAdminStatus"""
    defaultValue = 1


_CwapAdminStatus_Type.__name__ = "WanPartyAdminStatus"
_CwapAdminStatus_Object = MibTableColumn
cwapAdminStatus = _CwapAdminStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99998, 1, 1, 1, 1, 8),
    _CwapAdminStatus_Type()
)
cwapAdminStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwapAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    cwapAdminStatus.setDescription("The 'administrative status' of this party. ")
_CwapOperStatus_Type = WanPartyOperStatus
_CwapOperStatus_Object = MibTableColumn
cwapOperStatus = _CwapOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99998, 1, 1, 1, 1, 9),
    _CwapOperStatus_Type()
)
cwapOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwapOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    cwapOperStatus.setDescription("The 'operational status' of this party.")


class _CwapIdentifier_Type(Unsigned32):
    """Custom type cwapIdentifier based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CwapIdentifier_Type.__name__ = "Unsigned32"
_CwapIdentifier_Object = MibTableColumn
cwapIdentifier = _CwapIdentifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99998, 1, 1, 1, 1, 10),
    _CwapIdentifier_Type()
)
cwapIdentifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwapIdentifier.setStatus("current")
if mibBuilder.loadTexts:
    cwapIdentifier.setDescription("An arbitrary integer which serves to distinguish all parties on a node. This value is assigned by the managed system when a party is added. The use of this variable is implementation specific.")


class _CwapUploadCounter_Type(Unsigned32):
    """Custom type cwapUploadCounter based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CwapUploadCounter_Type.__name__ = "Unsigned32"
_CwapUploadCounter_Object = MibTableColumn
cwapUploadCounter = _CwapUploadCounter_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99998, 1, 1, 1, 1, 11),
    _CwapUploadCounter_Type()
)
cwapUploadCounter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwapUploadCounter.setStatus("current")
if mibBuilder.loadTexts:
    cwapUploadCounter.setDescription("This counter is used by the management station to determine if a party had been modified and requires further action from management station. The use of this variable is implementation specific. This functionality is conventionally achieved by time stamping using a time-of-day clock. However, in switches where time-of-day clock is not available, the following scheme is used: The upload counter is incremented, when: * assignment of a party to a cwapIdentifier. This happens when a party is added and assigned this cwapIdentifier. * de-assignment of connection from a cwapIdentifier. This happens when a connection is deleted. * When there is a status change done to this party.")
_CwapRootPhysicalId_Type = DisplayString
_CwapRootPhysicalId_Object = MibTableColumn
cwapRootPhysicalId = _CwapRootPhysicalId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99998, 1, 1, 1, 1, 12),
    _CwapRootPhysicalId_Type()
)
cwapRootPhysicalId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwapRootPhysicalId.setStatus("current")
if mibBuilder.loadTexts:
    cwapRootPhysicalId.setDescription("This object contains physical description of the physical interface the root resides. The presentation of this object is implementation specific.")
_CwapRowStatus_Type = RowStatus
_CwapRowStatus_Object = MibTableColumn
cwapRowStatus = _CwapRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99998, 1, 1, 1, 1, 13),
    _CwapRowStatus_Type()
)
cwapRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwapRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cwapRowStatus.setDescription("This object is used to create, modify or delete an entry in the ciscoWanAtmPartyTable. * A row may be created using the 'CreateAndGo' option. When the row is successfully created, the RowStatus would be set to 'active' by the agent. * A row may be deleted by setting the RowStatus to 'destroy'. ")
_CiscoWanAtmPartyMIBConform_ObjectIdentity = ObjectIdentity
ciscoWanAtmPartyMIBConform = _CiscoWanAtmPartyMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 99998, 2)
)
_CiscoWanAtmPartyMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoWanAtmPartyMIBCompliances = _CiscoWanAtmPartyMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 99998, 2, 1)
)
_CiscoWanAtmPartyMIBGroups_ObjectIdentity = ObjectIdentity
ciscoWanAtmPartyMIBGroups = _CiscoWanAtmPartyMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 99998, 2, 2)
)

# Managed Objects groups

ciscoWanAtmPartyGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 99998, 2, 2, 2)
)
ciscoWanAtmPartyGroup.setObjects(
      *(("CISCO-WAN-ATM-PARTY-MIB", "cwapNSAPAddress"),
        ("CISCO-WAN-ATM-PARTY-MIB", "cwapVpi"),
        ("CISCO-WAN-ATM-PARTY-MIB", "cwapVci"),
        ("CISCO-WAN-ATM-PARTY-MIB", "cwapAdminStatus"),
        ("CISCO-WAN-ATM-PARTY-MIB", "cwapOperStatus"),
        ("CISCO-WAN-ATM-PARTY-MIB", "cwapReroute"),
        ("CISCO-WAN-ATM-PARTY-MIB", "cwapIdentifier"),
        ("CISCO-WAN-ATM-PARTY-MIB", "cwapUploadCounter"),
        ("CISCO-WAN-ATM-PARTY-MIB", "cwapRootPhysicalId"),
        ("CISCO-WAN-ATM-PARTY-MIB", "cwapRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoWanAtmPartyGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWanAtmPartyGroup.setDescription("This group contains the information of a 'party' per each SPVC point-to-multipoint connection.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoWanAtmPartyMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 99998, 2, 1, 1)
)
ciscoWanAtmPartyMIBCompliance.setObjects(
    ("CISCO-WAN-ATM-PARTY-MIB", "ciscoWanAtmPartyGroup")
)
if mibBuilder.loadTexts:
    ciscoWanAtmPartyMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoWanAtmPartyMIBCompliance.setDescription("The compliance statement for SNMPv2 entities which implement one or more parties of an ATM point-to- multi-point connection.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-WAN-ATM-PARTY-MIB",
    **{"WanPartyAdminStatus": WanPartyAdminStatus,
       "WanPartyOperStatus": WanPartyOperStatus,
       "WanNsapAtmAddress": WanNsapAtmAddress,
       "ciscoWanAtmPartyMIB": ciscoWanAtmPartyMIB,
       "ciscoWanAtmPartyMIBNotifs": ciscoWanAtmPartyMIBNotifs,
       "ciscoWanAtmPartyMIBObjects": ciscoWanAtmPartyMIBObjects,
       "cwapConfig": cwapConfig,
       "cwapConfigTable": cwapConfigTable,
       "cwapConfigEntry": cwapConfigEntry,
       "cwapRootVpi": cwapRootVpi,
       "cwapRootVci": cwapRootVci,
       "cwapReference": cwapReference,
       "cwapNSAPAddress": cwapNSAPAddress,
       "cwapVpi": cwapVpi,
       "cwapVci": cwapVci,
       "cwapReroute": cwapReroute,
       "cwapAdminStatus": cwapAdminStatus,
       "cwapOperStatus": cwapOperStatus,
       "cwapIdentifier": cwapIdentifier,
       "cwapUploadCounter": cwapUploadCounter,
       "cwapRootPhysicalId": cwapRootPhysicalId,
       "cwapRowStatus": cwapRowStatus,
       "ciscoWanAtmPartyMIBConform": ciscoWanAtmPartyMIBConform,
       "ciscoWanAtmPartyMIBCompliances": ciscoWanAtmPartyMIBCompliances,
       "ciscoWanAtmPartyMIBCompliance": ciscoWanAtmPartyMIBCompliance,
       "ciscoWanAtmPartyMIBGroups": ciscoWanAtmPartyMIBGroups,
       "ciscoWanAtmPartyGroup": ciscoWanAtmPartyGroup}
)
