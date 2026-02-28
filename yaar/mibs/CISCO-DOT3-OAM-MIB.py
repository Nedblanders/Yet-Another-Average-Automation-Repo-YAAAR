# SNMP MIB module (CISCO-DOT3-OAM-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-DOT3-OAM-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:13:21 2026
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

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

(CounterBasedGauge64,) = mibBuilder.importSymbols(
    "HCNUM-TC",
    "CounterBasedGauge64")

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
 MacAddress,
 PhysAddress,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

cdot3OamMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 136)
)
if mibBuilder.loadTexts:
    cdot3OamMIB.setRevisions(
        ("2006-05-31 00:00",)
    )
if mibBuilder.loadTexts:
    cdot3OamMIB.setLastUpdated("200605310000Z")
if mibBuilder.loadTexts:
    cdot3OamMIB.setOrganization("Cisco Systems, Inc")
if mibBuilder.loadTexts:
    cdot3OamMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS Email: cs-ethermibs@cisco.com")
if mibBuilder.loadTexts:
    cdot3OamMIB.setDescription("The MIB module for managing the new Ethernet OAM features introduced by the Ethernet in the First Mile task force (IEEE 802.3ah). The functionality presented here is based on IEEE 802.3ah [802.3ah], released in October, 2004. [802.3ah] was prepared as an addendum to the standing version of IEEE 802.3 [802.3-2002] at the time. Since then, [802.3ah] has been merged into the base IEEE 802.3 specification in [802.3-2005]. In particular, this MIB focuses on the new OAM functions introduced in Clause 57 of [802.3ah]. The OAM functionality of Clause 57 is controlled by new management attributes introduced in Clause 30 of [802.3ah]. The OAM functions are not specific to any particular Ethernet physical layer, and can be generically applied to any Ethernet interface of [802.3-2002]. An Ethernet OAM protocol data unit is a valid Ethernet frame with a destination MAC address equal to the reserved MAC address for Slow Protocols (See 43B of [802.3ah]), a lengthOrType field equal to the reserved type for Slow Protocols, and a Slow Protocols subtype equal to that of the subtype reserved for Ethernet OAM. OAMPDU is used throughout this document as an abbreviation for Ethernet OAM protocol data unit. The following reference is used throughout this MIB module: [802.3ah] refers to: IEEE Std 802.3ah-2004: 'Draft amendment to - Information technology - Telecommunications and information exchange between systems - Local and metropolitan are networks - Specific requirements - Part 3: Carrier sense multiple access with collision detection (CSMA/CD) access method and physical layer specifications - Media Access Control Parameters, Physical Layers and Management Parameters for subscriber access networks', October 2004. [802.3-2002] refers to: IEEE Std 802.3-2002: 'Information technology - Telecommunications and information exchange between systems - Local and metropolitan are networks - Specific requirements - Part 3: Carrier sense multiple access with collision detection (CSMA/CD) access method and physical layer specifications - Media Access Control Parameters, Physical Layers and Management Parameters for subscriber access networks', March 2002. [802.3-2005] refers to: IEEE Std 802.3-2002: 'Information technology - Telecommunications and information exchange between systems - Local and metropolitan are networks - Specific requirements - Part 3: Carrier sense multiple access with collision detection (CSMA/CD) access method and physical layer specifications - Media Access Control Parameters, Physical Layers and Management Parameters for subscriber access networks', December 2005. [802-2001] refers to: 'IEEE Standard for LAN/MAN (Local Area Network/Metropolitan Area Network): Overview and Architecture', IEEE 802, June 2001.")


# Types definitions


# TEXTUAL-CONVENTIONS



class Cdot3Oui(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(3, 3),
    )
    fixed_length = 3

    if mibBuilder.loadTexts:
        description = "24-bit Organizationally Unique Identifier. Information on OUIs can be found in IEEE 802-2001 [802-2001] Clause 9."


# MIB Managed Objects in the order of their OIDs

_Cdot3OamNotifications_ObjectIdentity = ObjectIdentity
cdot3OamNotifications = _Cdot3OamNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 0)
)
_Cdot3OamObjects_ObjectIdentity = ObjectIdentity
cdot3OamObjects = _Cdot3OamObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1)
)
_Cdot3OamTable_Object = MibTable
cdot3OamTable = _Cdot3OamTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 1)
)
if mibBuilder.loadTexts:
    cdot3OamTable.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamTable.setDescription("This table contains the primary controls and status for the OAM capabilities of an Ethernet like interface. There will be one row in this table for each Ethernet like interface in the system that supports the OAM functions defined in [802.3ah]. ")
_Cdot3OamEntry_Object = MibTableRow
cdot3OamEntry = _Cdot3OamEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 1, 1)
)
cdot3OamEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cdot3OamEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamEntry.setDescription("An entry in the table, containing information on the Ethernet OAM function for a single Ethernet like interface. Entries in the table are created automatically for each interface supporting Ethernet OAM. The status of the row entry can be determined from cdot3OamOperStatus. A cdot3OamEntry is indexed in the cdot3OamTable by the ifIndex object of the Interfaces MIB. ")


class _Cdot3OamAdminState_Type(Integer32):
    """Custom type cdot3OamAdminState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("disabled", 1),
          ("enabled", 2))
    )


_Cdot3OamAdminState_Type.__name__ = "Integer32"
_Cdot3OamAdminState_Object = MibTableColumn
cdot3OamAdminState = _Cdot3OamAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 1, 1, 1),
    _Cdot3OamAdminState_Type()
)
cdot3OamAdminState.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdot3OamAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamAdminState.setReference("[802.3ah], 30.3.6.1.2")
if mibBuilder.loadTexts:
    cdot3OamAdminState.setDescription("This object is used to provision the default administrative OAM mode for this interface. This object represents the desired state of OAM for this interface. The cdot3OamAdminState always starts in the disabled(1) state until an explicit management action or configuration information retained by the system causes a transition to the enabled(2) state. When enabled(2), Ethernet OAM will attempt to operate over this interface. ")


class _Cdot3OamOperStatus_Type(Integer32):
    """Custom type cdot3OamOperStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10)
        )
    )
    namedValues = NamedValues(
        *(("disabled", 1),
          ("linkFault", 2),
          ("passiveWait", 3),
          ("activeSendLocal", 4),
          ("sendLocalAndRemote", 5),
          ("sendLocalAndRemoteOk", 6),
          ("oamPeeringLocallyRejected", 7),
          ("oamPeeringRemotelyRejected", 8),
          ("operational", 9),
          ("nonOperHalfDuplex", 10))
    )


_Cdot3OamOperStatus_Type.__name__ = "Integer32"
_Cdot3OamOperStatus_Object = MibTableColumn
cdot3OamOperStatus = _Cdot3OamOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 1, 1, 2),
    _Cdot3OamOperStatus_Type()
)
cdot3OamOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdot3OamOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamOperStatus.setReference("[802.3ah], 30.3.6.1.4, 30.3.6.1.10, 30.3.6.1.11")
if mibBuilder.loadTexts:
    cdot3OamOperStatus.setDescription("At initialization and failure conditions, two OAM entities on the same full-duplex Ethernet link begin a discovery phase to determine what OAM capabilities may be used on that link. The progress of this initialization is controlled by the OAM sublayer. This value is always disabled(1) if OAM is disabled on this interface via the cdot3OamAdminState. If the link has detected a fault and is transmitting OAMPDUs with a link fault indication, the value is linkFault(2). Also, if the interface is not operational (ifOperStatus is not up(1)), linkFault(2) is returned. Note that the object ifOperStatus may not be up(1) as a result of link failure or administrative action (ifAdminState being down(2) or testing(3)). The passiveWait(3) state is returned only by OAM entities in passive mode (cdot3OamMode) and reflects the state in which the OAM entity is waiting to see if the peer device is OAM capable. The activeSendLocal(4) value is used by active mode devices (cdot3OamMode) and reflects the OAM entity actively trying to discover whether the peer has OAM capability but has not yet made that determination. The state sendLocalAndRemote(5) reflects that the local OAM entity has discovered the peer but has not yet accepted or rejected the configuration of the peer. The local device can, for whatever reason, decide that the peer device is unacceptable and decline OAM peering. If the local OAM entity rejects the peer OAM entity, the state becomes oamPeeringLocallyRejected(7). If the OAM peering is allowed by the local device, the state moves to sendLocalAndRemoteOk(6). Note that both the sendLocalAndRemote(5) and oamPeeringLocallyRejected(7) states fall within the state SEND_LOCAL_REMOTE of the Discovery state diagram [802.3ah, Figure 57-5], with the difference being whether the local OAM client has actively rejected the peering or has just not indicated any decision yet. Whether a peering decision has been made is indicated via the local flags field in the OAMPDU (reflected in the aOAMLocalFlagsField of 30.3.6.1.10). If the remote OAM entity rejects the peering, the state becomes oamPeeringRemotelyRejected(8). Note that both the sendLocalAndRemoteOk(6) and oamPeeringRemotelyRejected(8) states fall within the state SEND_LOCAL_REMOTE_OK of the Discovery state diagram [802.3ah, Figure 57-5], with the difference being whether the remote OAM client has rejected the peering or has just not yet decided. This is indicated via the remote flags field in the OAM PDU (reflected in the aOAMRemoteFlagsField of 30.3.6.1.11). When the local OAM entity learns that both it and the remote OAM entity have accepted the peering, the state moves to operational(9) corresponding to the SEND_ANY state of the Discovery state diagram [802.3ah, Figure 57-5]. Since Ethernet OAM functions are not designed to work completely over half-duplex interfaces, the value nonOperHalfDuplex(10) is returned whenever Ethernet OAM is enabled (cdot3OamAdminState is enabled(1)) but the interface is in half-duplex operation. ")


class _Cdot3OamMode_Type(Integer32):
    """Custom type cdot3OamMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("active", 1),
          ("passive", 2))
    )


_Cdot3OamMode_Type.__name__ = "Integer32"
_Cdot3OamMode_Object = MibTableColumn
cdot3OamMode = _Cdot3OamMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 1, 1, 3),
    _Cdot3OamMode_Type()
)
cdot3OamMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdot3OamMode.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamMode.setReference("[802.3ah], 30.3.6.1.3")
if mibBuilder.loadTexts:
    cdot3OamMode.setDescription("This object configures the mode of OAM operation for this Ethernet like interface. OAM on Ethernet interfaces may be in 'active' mode or 'passive' mode. These two modes differ in that active mode provides additional capabilities to initiate monitoring activities with the remote OAM peer entity, while passive mode generally waits for the peer to initiate OAM actions with it. As an example, an active OAM entity can put the remote OAM entity in a loopback state, where a passive OAM entity cannot. The default value of cdot3OamMode is dependent on the type of system on which this Ethernet like interface resides. The default value should be 'active(1)' unless it is known that this system should take on a subservient role to the other device connected over this interface. Changing this value results in incrementing the configuration revision field of locally generated OAMPDUs (30.3.6.1.12) and potentially re-doing the OAM discovery process if the cdot3OamOperStatus was already operational(9). ")


class _Cdot3OamMaxOamPduSize_Type(Unsigned32):
    """Custom type cdot3OamMaxOamPduSize based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(64, 1518),
    )


_Cdot3OamMaxOamPduSize_Type.__name__ = "Unsigned32"
_Cdot3OamMaxOamPduSize_Object = MibTableColumn
cdot3OamMaxOamPduSize = _Cdot3OamMaxOamPduSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 1, 1, 4),
    _Cdot3OamMaxOamPduSize_Type()
)
cdot3OamMaxOamPduSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdot3OamMaxOamPduSize.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamMaxOamPduSize.setUnits("octets")
if mibBuilder.loadTexts:
    cdot3OamMaxOamPduSize.setReference("[802.3ah], 30.3.6.1.8")
if mibBuilder.loadTexts:
    cdot3OamMaxOamPduSize.setDescription("The largest OAMPDU that the OAM entity supports. OAM entities exchange maximum OAMPDU sizes and negotiate to use the smaller of the two maximum OAMPDU sizes between the peers. This value is determined by the local implementation. ")


class _Cdot3OamConfigRevision_Type(Unsigned32):
    """Custom type cdot3OamConfigRevision based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_Cdot3OamConfigRevision_Type.__name__ = "Unsigned32"
_Cdot3OamConfigRevision_Object = MibTableColumn
cdot3OamConfigRevision = _Cdot3OamConfigRevision_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 1, 1, 5),
    _Cdot3OamConfigRevision_Type()
)
cdot3OamConfigRevision.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdot3OamConfigRevision.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamConfigRevision.setReference("[802.3ah], 30.3.6.1.12")
if mibBuilder.loadTexts:
    cdot3OamConfigRevision.setDescription("The configuration revision of the OAM entity as reflected in the latest OAMPDU sent by the OAM entity. The config revision is used by OAM entities to indicate configuration changes have occurred which might require the peer OAM entity to re-evaluate whether OAM peering is allowed. ")


class _Cdot3OamFunctionsSupported_Type(Bits):
    """Custom type cdot3OamFunctionsSupported based on Bits"""
    namedValues = NamedValues(
        *(("unidirectionalSupport", 0),
          ("loopbackSupport", 1),
          ("eventSupport", 2),
          ("variableSupport", 3))
    )

_Cdot3OamFunctionsSupported_Type.__name__ = "Bits"
_Cdot3OamFunctionsSupported_Object = MibTableColumn
cdot3OamFunctionsSupported = _Cdot3OamFunctionsSupported_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 1, 1, 6),
    _Cdot3OamFunctionsSupported_Type()
)
cdot3OamFunctionsSupported.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdot3OamFunctionsSupported.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamFunctionsSupported.setReference("[802.3ah], 30.3.6.1.6")
if mibBuilder.loadTexts:
    cdot3OamFunctionsSupported.setDescription("The OAM functions supported on this Ethernet like interface. OAM consists of separate functional sets beyond the basic discovery process which is always required. These functional groups can be supported independently by any implementation. These values are communicated to the peer via the local configuration field of Information OAMPDUs. Setting 'unidirectionalSupport(0)' indicates that the OAM entity supports the transmission of OAMPDUs on links that are operating in unidirectional mode (traffic flowing in one direction only). Setting 'loopbackSupport(1)' indicates the OAM entity can initiate and respond to loopback commands. Setting 'eventSupport(2)' indicates the OAM entity can send and receive Event Notification OAMPDUs. Setting 'variableSupport(3)' indicates the OAM entity can send and receive Variable Request and Response OAMPDUs. ")
_Cdot3OamPeerTable_Object = MibTable
cdot3OamPeerTable = _Cdot3OamPeerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 2)
)
if mibBuilder.loadTexts:
    cdot3OamPeerTable.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamPeerTable.setDescription("This table contains information about the OAM peer for a particular Ethernet like interface. OAM entities communicate with a single OAM peer entity on Ethernet links on which OAM is enabled and operating properly. There is one entry in this table for each entry in the cdot3OamTable for which information on the peer OAM entity is available. ")
_Cdot3OamPeerEntry_Object = MibTableRow
cdot3OamPeerEntry = _Cdot3OamPeerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 2, 1)
)
cdot3OamPeerEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cdot3OamPeerEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamPeerEntry.setDescription("An entry in the table, containing information on the peer OAM entity for a single Ethernet like interface. Note that there is at most one OAM peer for each Ethernet like interface. Entries are automatically created when information about the OAM peer entity becomes available, and automatically deleted when the OAM peer entity is no longer in communication. Peer information is not available when cdot3OamOperStatus is disabled(1), linkFault(2), passiveWait(3), activeSendLocal(4). or nonOperHalfDuplex(10)). ")
_Cdot3OamPeerMacAddress_Type = MacAddress
_Cdot3OamPeerMacAddress_Object = MibTableColumn
cdot3OamPeerMacAddress = _Cdot3OamPeerMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 2, 1, 1),
    _Cdot3OamPeerMacAddress_Type()
)
cdot3OamPeerMacAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdot3OamPeerMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamPeerMacAddress.setReference("[802.3ah], 30.3.6.1.5.")
if mibBuilder.loadTexts:
    cdot3OamPeerMacAddress.setDescription("The MAC address of the peer OAM entity. The MAC address is derived from the most recently received OAMPDU. ")
_Cdot3OamPeerVendorOui_Type = Cdot3Oui
_Cdot3OamPeerVendorOui_Object = MibTableColumn
cdot3OamPeerVendorOui = _Cdot3OamPeerVendorOui_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 2, 1, 2),
    _Cdot3OamPeerVendorOui_Type()
)
cdot3OamPeerVendorOui.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdot3OamPeerVendorOui.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamPeerVendorOui.setReference("[802.3ah], 30.3.6.1.16.")
if mibBuilder.loadTexts:
    cdot3OamPeerVendorOui.setDescription("The OUI of the OAM peer as reflected in the latest Information OAMPDU received with a Local Information TLV. The OUI can be used to identify the vendor of the remote OAM entity. This value is initialized to zero before any Local Information TLV is received. ")
_Cdot3OamPeerVendorInfo_Type = Unsigned32
_Cdot3OamPeerVendorInfo_Object = MibTableColumn
cdot3OamPeerVendorInfo = _Cdot3OamPeerVendorInfo_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 2, 1, 3),
    _Cdot3OamPeerVendorInfo_Type()
)
cdot3OamPeerVendorInfo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdot3OamPeerVendorInfo.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamPeerVendorInfo.setReference("[802.3ah], 30.3.6.1.17.")
if mibBuilder.loadTexts:
    cdot3OamPeerVendorInfo.setDescription("The Vendor Info of the OAM peer as reflected in the latest Information OAMPDU received with a Local Information TLV. The vendor information field is within the Local Information TLV, and can be used to determine additional information about the peer entity. The format of the vendor information is unspecified within the 32-bit field. This value is initialized to zero before any Local Information TLV is received. ")


class _Cdot3OamPeerMode_Type(Integer32):
    """Custom type cdot3OamPeerMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("active", 1),
          ("passive", 2),
          ("unknown", 3))
    )


_Cdot3OamPeerMode_Type.__name__ = "Integer32"
_Cdot3OamPeerMode_Object = MibTableColumn
cdot3OamPeerMode = _Cdot3OamPeerMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 2, 1, 4),
    _Cdot3OamPeerMode_Type()
)
cdot3OamPeerMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdot3OamPeerMode.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamPeerMode.setReference("[802.3ah], 30.3.6.1.7.")
if mibBuilder.loadTexts:
    cdot3OamPeerMode.setDescription("The mode of the OAM peer as reflected in the latest Information OAMPDU received with a Local Information TLV. The mode of the peer can be determined from the Configuration field in the Local Information TLV of the last Information OAMPDU received from the peer. The value is unknown(3) whenever no Local Information TLV has been received. The values of active(1) and passive(2) are returned when a Local Information TLV has been received indicating the peer is in active or passive mode, respectively. ")


class _Cdot3OamPeerMaxOamPduSize_Type(Unsigned32):
    """Custom type cdot3OamPeerMaxOamPduSize based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1518),
    )


_Cdot3OamPeerMaxOamPduSize_Type.__name__ = "Unsigned32"
_Cdot3OamPeerMaxOamPduSize_Object = MibTableColumn
cdot3OamPeerMaxOamPduSize = _Cdot3OamPeerMaxOamPduSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 2, 1, 5),
    _Cdot3OamPeerMaxOamPduSize_Type()
)
cdot3OamPeerMaxOamPduSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdot3OamPeerMaxOamPduSize.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamPeerMaxOamPduSize.setUnits("octets")
if mibBuilder.loadTexts:
    cdot3OamPeerMaxOamPduSize.setReference("[802.3ah], 30.3.6.1.9.")
if mibBuilder.loadTexts:
    cdot3OamPeerMaxOamPduSize.setDescription("The maximum size of OAMPDU supported by the peer as reflected in the latest Information OAMPDU received with a Local Information TLV. Ethernet OAM on this interface must not use OAMPDUs that exceed this size. The maximum OAMPDU size can be determined from the PDU Configuration field of the Local Information TLV of the last Information OAMPDU received from the peer. A value of zero is returned if no Local Information TLV has been received. Otherwise, the value of the OAM peer's maximum OAMPDU size is returned in this value. Note that the values 1..63 are invalid sizes for Ethernet frames and should never appear. ")


class _Cdot3OamPeerConfigRevision_Type(Unsigned32):
    """Custom type cdot3OamPeerConfigRevision based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_Cdot3OamPeerConfigRevision_Type.__name__ = "Unsigned32"
_Cdot3OamPeerConfigRevision_Object = MibTableColumn
cdot3OamPeerConfigRevision = _Cdot3OamPeerConfigRevision_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 2, 1, 6),
    _Cdot3OamPeerConfigRevision_Type()
)
cdot3OamPeerConfigRevision.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdot3OamPeerConfigRevision.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamPeerConfigRevision.setReference("[802.3ah], 30.3.6.1.13.")
if mibBuilder.loadTexts:
    cdot3OamPeerConfigRevision.setDescription("The configuration revision of the OAM peer as reflected in the latest OAMPDU. This attribute is changed by the peer whenever it has a local configuration change for Ethernet OAM this interface. The configuration revision can be determined from the Revision field of the Local Information TLV of the most recently received Information OAMPDU with a Local Information TLV. A value of zero is returned if no Local Information TLV has been received. ")


class _Cdot3OamPeerFunctionsSupported_Type(Bits):
    """Custom type cdot3OamPeerFunctionsSupported based on Bits"""
    namedValues = NamedValues(
        *(("unidirectionalSupport", 0),
          ("loopbackSupport", 1),
          ("eventSupport", 2),
          ("variableSupport", 3))
    )

_Cdot3OamPeerFunctionsSupported_Type.__name__ = "Bits"
_Cdot3OamPeerFunctionsSupported_Object = MibTableColumn
cdot3OamPeerFunctionsSupported = _Cdot3OamPeerFunctionsSupported_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 2, 1, 7),
    _Cdot3OamPeerFunctionsSupported_Type()
)
cdot3OamPeerFunctionsSupported.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdot3OamPeerFunctionsSupported.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamPeerFunctionsSupported.setReference("[802.3ah], REFERENCE 30.3.6.1.7.")
if mibBuilder.loadTexts:
    cdot3OamPeerFunctionsSupported.setDescription("The OAM functions supported on this Ethernet like interface. OAM consists of separate functionality sets above the basic discovery process. This value indicates the capabilities of the peer OAM entity with respect to these functions. This value is initialized so all bits are clear. If unidirectionalSupport(0) is set, then the peer OAM entity supports sending OAM frames on Ethernet interfaces when the receive path is known to be inoperable. If loopbackSupport(1) is set, then the peer OAM entity can send and receive OAM loopback commands. If eventSupport(2) is set, then the peer OAM entity can send and receive event OAMPDUs to signal various error conditions. If variableSupport(3) is set, then the peer OAM entity can send and receive variable requests to monitor attribute value as described in Clause 57 of [802.3ah]. The capabilities of the OAM peer can be determined from the configuration field of the Local Information TLV of the most recently received Information OAMPDU with a Local Information TLV. All zeros are returned if no Local Information TLV has yet been received. ")
_Cdot3OamLoopbackTable_Object = MibTable
cdot3OamLoopbackTable = _Cdot3OamLoopbackTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 3)
)
if mibBuilder.loadTexts:
    cdot3OamLoopbackTable.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamLoopbackTable.setDescription("This table contains controls for the loopback state of the local link as well as indicating the status of the loopback function. There is one entry in this table for each entry in cdot3OamTable that supports loopback functionality (where cdot3OamFunctionsSupported includes the loopbackSupport bit set). Loopback can be used to place the remote OAM entity in a state where every received frame (except OAMPDUs) is echoed back over the same interface on which they were received. In this state, at the remote entity, 'normal' traffic is disabled as only the looped back frames are transmitted on the interface. Loopback is thus an intrusive operation that prohibits normal data flow and should be used accordingly. ")
_Cdot3OamLoopbackEntry_Object = MibTableRow
cdot3OamLoopbackEntry = _Cdot3OamLoopbackEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 3, 1)
)
cdot3OamLoopbackEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cdot3OamLoopbackEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamLoopbackEntry.setDescription("An entry in the table, containing information on the loopback status for a single Ethernet like interface. Entries in the table are automatically created whenever the local OAM entity supports loopback capabilities. The loopback status on the interface can be determined from the cdot3OamLoopbackStatus object. ")


class _Cdot3OamLoopbackStatus_Type(Integer32):
    """Custom type cdot3OamLoopbackStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("noLoopback", 1),
          ("initiatingLoopback", 2),
          ("remoteLoopback", 3),
          ("terminatingLoopback", 4),
          ("localLoopback", 5),
          ("unknown", 6))
    )


_Cdot3OamLoopbackStatus_Type.__name__ = "Integer32"
_Cdot3OamLoopbackStatus_Object = MibTableColumn
cdot3OamLoopbackStatus = _Cdot3OamLoopbackStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 3, 1, 1),
    _Cdot3OamLoopbackStatus_Type()
)
cdot3OamLoopbackStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdot3OamLoopbackStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamLoopbackStatus.setReference("[802.3ah], REFERENCE 57.2.11, 30.3.61.14, 30.3.6.1.15")
if mibBuilder.loadTexts:
    cdot3OamLoopbackStatus.setDescription("The loopback status of the OAM entity. This status is determined by a combination of the local parser and multiplexer states, the remote parser and multiplexer states, as well as by the actions of the local OAM client. When operating in normal mode with no loopback in progress, the status reads noLoopback(1). The values initiatingLooopback(2) and terminatingLoopback(4) can be read or written. The other values can only be read - they can never be written. Writing initiatingLoopback causes the local OAM entity to start the loopback process with its peer. This value can only be written when the status is noLoopback(1). Writing the value initiatingLoopback(2) in any other state has no effect. When in remoteLoopback(3), writing terminatingLoopback(4) causes the local OAM entity to initiate the termination of the loopback state. Writing terminatingLoopack(4) in any other state has no effect. If the OAM client initiates a looopback and has sent an Loopback OAMPDU and is waiting for a response, where the local parser and multiplexer states are DISCARD (see [802.3ah, 57.2.11.1]), the status is 'initiatingLoopback'. In this case, the local OAM entity has yet to receive any acknowledgement that the remote OAM entity has received its loopback command request. If the local OAM client knows that the remote OAM entity is in loopback mode (via the remote state information as described in [802.3ah, 57.2.11.1, 30.3.6.1.15]), the status is remoteLoopback(3). If the local OAM client is in the process of terminating the remote loopback [802.3ah, 57.2.11.3, 30.3.6.1.14], with its local multiplexer and parser states in DISCARD, the status is terminatingLoopback(4). If the remote OAM client has put the local OAM entity in loopback mode as indicated by its local parser state, the status is localLoopback(5). The unknown(6) status indicates the parser and multiplexer combination is unexpected. This status may be returned if the OAM loopback is in a transition state but should not persist. The values of this attribute correspond to the following values of the local and remote parser and multiplexer states. value LclPrsr LclMux RmtPrsr RmtMux noLoopback FWD FWD FWD FWD initLoopback DISCARD DISCARD FWD FWD rmtLoopback DISCARD FWD LPBK DISCARD tmtngLoopback DISCARD DISCARD LPBK DISCARD lclLoopback LPBK DISCARD DISCARD FWD unknown *** any other combination *** ")


class _Cdot3OamLoopbackIgnoreRx_Type(Integer32):
    """Custom type cdot3OamLoopbackIgnoreRx based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("ignore", 1),
          ("process", 2))
    )


_Cdot3OamLoopbackIgnoreRx_Type.__name__ = "Integer32"
_Cdot3OamLoopbackIgnoreRx_Object = MibTableColumn
cdot3OamLoopbackIgnoreRx = _Cdot3OamLoopbackIgnoreRx_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 3, 1, 2),
    _Cdot3OamLoopbackIgnoreRx_Type()
)
cdot3OamLoopbackIgnoreRx.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdot3OamLoopbackIgnoreRx.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamLoopbackIgnoreRx.setReference("[802.3ah], REFERENCE 57.2.11, 30.3.61.14, 30.3.6.1.15")
if mibBuilder.loadTexts:
    cdot3OamLoopbackIgnoreRx.setDescription("Since OAM loopback is a disruptive operation (user traffic does not pass), this attribute provides a mechanism to provide controls over whether received OAM loopback commands are processed or ignored. When the value is ignore(1), received loopback commands are ignored. When the value is process(2), OAM loopback commands are processed. The default value is to ignore loopback commands (ignore(1)). ")
_Cdot3OamStatsTable_Object = MibTable
cdot3OamStatsTable = _Cdot3OamStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 4)
)
if mibBuilder.loadTexts:
    cdot3OamStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamStatsTable.setDescription("This table contains statistics for the OAM function on a particular Ethernet like interface. There is an entry in the table for every entry in the cdot3OamTable. The counters in this table are defined as 32-bit entries to match the counter size as defined in [802.3ah]. Given the OAM protocol is a slow protocol, the counters increment at a slow rate. ")
_Cdot3OamStatsEntry_Object = MibTableRow
cdot3OamStatsEntry = _Cdot3OamStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 4, 1)
)
cdot3OamStatsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cdot3OamStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamStatsEntry.setDescription("An entry in the table, containing statistics information on the Ethernet OAM function for a single Ethernet like interface. Entries are automatically created for every entry in the cdot3OamTable. Counters are maintained across transitions in cdot3OamOperStatus. ")
_Cdot3OamInformationTx_Type = Counter32
_Cdot3OamInformationTx_Object = MibTableColumn
cdot3OamInformationTx = _Cdot3OamInformationTx_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 4, 1, 1),
    _Cdot3OamInformationTx_Type()
)
cdot3OamInformationTx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdot3OamInformationTx.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamInformationTx.setUnits("frames")
if mibBuilder.loadTexts:
    cdot3OamInformationTx.setReference("[802.3ah], 30.3.6.1.20.")
if mibBuilder.loadTexts:
    cdot3OamInformationTx.setDescription("A count of the number of Information OAMPDUs transmitted on this interface. Discontinuities of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of the ifCounterDiscontinuityTime. ")
_Cdot3OamInformationRx_Type = Counter32
_Cdot3OamInformationRx_Object = MibTableColumn
cdot3OamInformationRx = _Cdot3OamInformationRx_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 4, 1, 2),
    _Cdot3OamInformationRx_Type()
)
cdot3OamInformationRx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdot3OamInformationRx.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamInformationRx.setUnits("frames")
if mibBuilder.loadTexts:
    cdot3OamInformationRx.setReference("[802.3ah], 30.3.6.1.21.")
if mibBuilder.loadTexts:
    cdot3OamInformationRx.setDescription("A count of the number of Information OAMPDUs received on this interface. Discontinuities of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of the ifCounterDiscontinuityTime. ")
_Cdot3OamUniqueEventNotificationTx_Type = Counter32
_Cdot3OamUniqueEventNotificationTx_Object = MibTableColumn
cdot3OamUniqueEventNotificationTx = _Cdot3OamUniqueEventNotificationTx_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 4, 1, 3),
    _Cdot3OamUniqueEventNotificationTx_Type()
)
cdot3OamUniqueEventNotificationTx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdot3OamUniqueEventNotificationTx.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamUniqueEventNotificationTx.setUnits("frames")
if mibBuilder.loadTexts:
    cdot3OamUniqueEventNotificationTx.setReference("[802.3ah], 30.3.6.1.22.")
if mibBuilder.loadTexts:
    cdot3OamUniqueEventNotificationTx.setDescription("A count of the number of unique Event OAMPDUs transmitted on this interface. Event notifications may be sent in duplicate to increase the probability of successfully being received, given the possibility that a frame may be lost in transit. Duplicate Event Notification transmissions are counted by cdot3OamDuplicateEventNotificationTx. A unique Event Notification OAMPDU is indicated as an Event Notification OAMPDU with a Sequence Number field that is distinct from the previously transmitted Event Notification OAMPDU Sequence Number. Discontinuities of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of the ifCounterDiscontinuityTime. ")
_Cdot3OamUniqueEventNotificationRx_Type = Counter32
_Cdot3OamUniqueEventNotificationRx_Object = MibTableColumn
cdot3OamUniqueEventNotificationRx = _Cdot3OamUniqueEventNotificationRx_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 4, 1, 4),
    _Cdot3OamUniqueEventNotificationRx_Type()
)
cdot3OamUniqueEventNotificationRx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdot3OamUniqueEventNotificationRx.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamUniqueEventNotificationRx.setUnits("frames")
if mibBuilder.loadTexts:
    cdot3OamUniqueEventNotificationRx.setReference("[802.3ah], 30.3.6.1.24.")
if mibBuilder.loadTexts:
    cdot3OamUniqueEventNotificationRx.setDescription("A count of the number of unique Event OAMPDUs received on this interface. Event notification OAMPDUs may be sent in duplicate to increase the probability of successfully being received, given the possibility that a frame may be lost in transit. Duplicate Event Notification receptions are counted by cdot3OamDuplicateEventNotificationRx. A unique Event Notification OAMPDU is indicated as an Event Notification OAMPDU with a Sequence Number field that is distinct from the previously received Event Notification OAMPDU Sequence Number. Discontinuities of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of the ifCounterDiscontinuityTime. ")
_Cdot3OamDuplicateEventNotificationTx_Type = Counter32
_Cdot3OamDuplicateEventNotificationTx_Object = MibTableColumn
cdot3OamDuplicateEventNotificationTx = _Cdot3OamDuplicateEventNotificationTx_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 4, 1, 5),
    _Cdot3OamDuplicateEventNotificationTx_Type()
)
cdot3OamDuplicateEventNotificationTx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdot3OamDuplicateEventNotificationTx.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamDuplicateEventNotificationTx.setUnits("frames")
if mibBuilder.loadTexts:
    cdot3OamDuplicateEventNotificationTx.setReference("[802.3ah], 30.3.6.1.23.")
if mibBuilder.loadTexts:
    cdot3OamDuplicateEventNotificationTx.setDescription("A count of the number of duplicate Event OAMPDUs transmitted on this interface. Event notification OAMPDUs may be sent in duplicate to increase the probability of successfully being received, given the possibility that a frame may be lost in transit. A duplicate Event Notification OAMPDU is indicated as an Event Notification OAMPDU with a Sequence Number field that is identical to the previously transmitted Event Notification OAMPDU Sequence Number. Discontinuities of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of the ifCounterDiscontinuityTime. ")
_Cdot3OamDuplicateEventNotificationRx_Type = Counter32
_Cdot3OamDuplicateEventNotificationRx_Object = MibTableColumn
cdot3OamDuplicateEventNotificationRx = _Cdot3OamDuplicateEventNotificationRx_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 4, 1, 6),
    _Cdot3OamDuplicateEventNotificationRx_Type()
)
cdot3OamDuplicateEventNotificationRx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdot3OamDuplicateEventNotificationRx.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamDuplicateEventNotificationRx.setUnits("frames")
if mibBuilder.loadTexts:
    cdot3OamDuplicateEventNotificationRx.setReference("[802.3ah], 30.3.6.1.25.")
if mibBuilder.loadTexts:
    cdot3OamDuplicateEventNotificationRx.setDescription("A count of the number of duplicate Event OAMPDUs received on this interface. Event notification OAMPDUs may be sent in duplicate to increase the probability of successfully being received, given the possibility that a frame may be lost in transit. A duplicate Event Notification OAMPDU is indicated as an Event Notification OAMPDU with a Sequence Number field that is identical to the previously received Event Notification OAMPDU Sequence Number. Discontinuities of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of the ifCounterDiscontinuityTime. ")
_Cdot3OamLoopbackControlTx_Type = Counter32
_Cdot3OamLoopbackControlTx_Object = MibTableColumn
cdot3OamLoopbackControlTx = _Cdot3OamLoopbackControlTx_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 4, 1, 7),
    _Cdot3OamLoopbackControlTx_Type()
)
cdot3OamLoopbackControlTx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdot3OamLoopbackControlTx.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamLoopbackControlTx.setUnits("frames")
if mibBuilder.loadTexts:
    cdot3OamLoopbackControlTx.setReference("[802.3ah], 30.3.6.1.26.")
if mibBuilder.loadTexts:
    cdot3OamLoopbackControlTx.setDescription("A count of the number of Loopback Control OAMPDUs transmitted on this interface. Discontinuities of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of the ifCounterDiscontinuityTime. ")
_Cdot3OamLoopbackControlRx_Type = Counter32
_Cdot3OamLoopbackControlRx_Object = MibTableColumn
cdot3OamLoopbackControlRx = _Cdot3OamLoopbackControlRx_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 4, 1, 8),
    _Cdot3OamLoopbackControlRx_Type()
)
cdot3OamLoopbackControlRx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdot3OamLoopbackControlRx.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamLoopbackControlRx.setUnits("frames")
if mibBuilder.loadTexts:
    cdot3OamLoopbackControlRx.setReference("[802.3ah], 30.3.6.1.27.")
if mibBuilder.loadTexts:
    cdot3OamLoopbackControlRx.setDescription("A count of the number of Loopback Control OAMPDUs received on this interface. Discontinuities of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of the ifCounterDiscontinuityTime. ")
_Cdot3OamVariableRequestTx_Type = Counter32
_Cdot3OamVariableRequestTx_Object = MibTableColumn
cdot3OamVariableRequestTx = _Cdot3OamVariableRequestTx_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 4, 1, 9),
    _Cdot3OamVariableRequestTx_Type()
)
cdot3OamVariableRequestTx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdot3OamVariableRequestTx.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamVariableRequestTx.setUnits("frames")
if mibBuilder.loadTexts:
    cdot3OamVariableRequestTx.setReference("[802.3ah], 30.3.6.1.28.")
if mibBuilder.loadTexts:
    cdot3OamVariableRequestTx.setDescription("A count of the number of Variable Request OAMPDUs transmitted on this interface. Discontinuities of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of the ifCounterDiscontinuityTime. ")
_Cdot3OamVariableRequestRx_Type = Counter32
_Cdot3OamVariableRequestRx_Object = MibTableColumn
cdot3OamVariableRequestRx = _Cdot3OamVariableRequestRx_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 4, 1, 10),
    _Cdot3OamVariableRequestRx_Type()
)
cdot3OamVariableRequestRx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdot3OamVariableRequestRx.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamVariableRequestRx.setUnits("frames")
if mibBuilder.loadTexts:
    cdot3OamVariableRequestRx.setReference("[802.3ah], 30.3.6.1.29.")
if mibBuilder.loadTexts:
    cdot3OamVariableRequestRx.setDescription("A count of the number of Variable Request OAMPDUs received on this interface. Discontinuities of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of the ifCounterDiscontinuityTime. ")
_Cdot3OamVariableResponseTx_Type = Counter32
_Cdot3OamVariableResponseTx_Object = MibTableColumn
cdot3OamVariableResponseTx = _Cdot3OamVariableResponseTx_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 4, 1, 11),
    _Cdot3OamVariableResponseTx_Type()
)
cdot3OamVariableResponseTx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdot3OamVariableResponseTx.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamVariableResponseTx.setUnits("frames")
if mibBuilder.loadTexts:
    cdot3OamVariableResponseTx.setReference("[802.3ah], 30.3.6.1.30.")
if mibBuilder.loadTexts:
    cdot3OamVariableResponseTx.setDescription("A count of the number of Variable Response OAMPDUs transmitted on this interface. Discontinuities of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of the ifCounterDiscontinuityTime. ")
_Cdot3OamVariableResponseRx_Type = Counter32
_Cdot3OamVariableResponseRx_Object = MibTableColumn
cdot3OamVariableResponseRx = _Cdot3OamVariableResponseRx_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 4, 1, 12),
    _Cdot3OamVariableResponseRx_Type()
)
cdot3OamVariableResponseRx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdot3OamVariableResponseRx.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamVariableResponseRx.setUnits("frames")
if mibBuilder.loadTexts:
    cdot3OamVariableResponseRx.setReference("[802.3ah], 30.3.6.1.31.")
if mibBuilder.loadTexts:
    cdot3OamVariableResponseRx.setDescription("A count of the number of Variable Response OAMPDUs received on this interface. Discontinuities of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of the ifCounterDiscontinuityTime. ")
_Cdot3OamOrgSpecificTx_Type = Counter32
_Cdot3OamOrgSpecificTx_Object = MibTableColumn
cdot3OamOrgSpecificTx = _Cdot3OamOrgSpecificTx_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 4, 1, 13),
    _Cdot3OamOrgSpecificTx_Type()
)
cdot3OamOrgSpecificTx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdot3OamOrgSpecificTx.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamOrgSpecificTx.setUnits("frames")
if mibBuilder.loadTexts:
    cdot3OamOrgSpecificTx.setReference("[802.3ah], 30.3.6.1.32.")
if mibBuilder.loadTexts:
    cdot3OamOrgSpecificTx.setDescription("A count of the number of Organization Specific OAMPDUs transmitted on this interface. Discontinuities of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of the ifCounterDiscontinuityTime. ")
_Cdot3OamOrgSpecificRx_Type = Counter32
_Cdot3OamOrgSpecificRx_Object = MibTableColumn
cdot3OamOrgSpecificRx = _Cdot3OamOrgSpecificRx_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 4, 1, 14),
    _Cdot3OamOrgSpecificRx_Type()
)
cdot3OamOrgSpecificRx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdot3OamOrgSpecificRx.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamOrgSpecificRx.setUnits("frames")
if mibBuilder.loadTexts:
    cdot3OamOrgSpecificRx.setReference("[802.3ah], 30.3.6.1.33.")
if mibBuilder.loadTexts:
    cdot3OamOrgSpecificRx.setDescription("A count of the number of Organization Specific OAMPDUs received on this interface. Discontinuities of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of the ifCounterDiscontinuityTime. ")
_Cdot3OamUnsupportedCodesTx_Type = Counter32
_Cdot3OamUnsupportedCodesTx_Object = MibTableColumn
cdot3OamUnsupportedCodesTx = _Cdot3OamUnsupportedCodesTx_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 4, 1, 15),
    _Cdot3OamUnsupportedCodesTx_Type()
)
cdot3OamUnsupportedCodesTx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdot3OamUnsupportedCodesTx.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamUnsupportedCodesTx.setUnits("frames")
if mibBuilder.loadTexts:
    cdot3OamUnsupportedCodesTx.setReference("[802.3ah], 30.3.6.1.18.")
if mibBuilder.loadTexts:
    cdot3OamUnsupportedCodesTx.setDescription("A count of the number of OAMPDUs transmitted on this interface with an unsupported op-code. Discontinuities of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of the ifCounterDiscontinuityTime. ")
_Cdot3OamUnsupportedCodesRx_Type = Counter32
_Cdot3OamUnsupportedCodesRx_Object = MibTableColumn
cdot3OamUnsupportedCodesRx = _Cdot3OamUnsupportedCodesRx_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 4, 1, 16),
    _Cdot3OamUnsupportedCodesRx_Type()
)
cdot3OamUnsupportedCodesRx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdot3OamUnsupportedCodesRx.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamUnsupportedCodesRx.setUnits("frames")
if mibBuilder.loadTexts:
    cdot3OamUnsupportedCodesRx.setReference("[802.3ah], 30.3.6.1.19.")
if mibBuilder.loadTexts:
    cdot3OamUnsupportedCodesRx.setDescription("A count of the number of OAMPDUs received on this interface with an unsupported op-code. Discontinuities of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of the ifCounterDiscontinuityTime. ")
_Cdot3OamFramesLostDueToOam_Type = Counter32
_Cdot3OamFramesLostDueToOam_Object = MibTableColumn
cdot3OamFramesLostDueToOam = _Cdot3OamFramesLostDueToOam_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 4, 1, 17),
    _Cdot3OamFramesLostDueToOam_Type()
)
cdot3OamFramesLostDueToOam.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdot3OamFramesLostDueToOam.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamFramesLostDueToOam.setUnits("frames")
if mibBuilder.loadTexts:
    cdot3OamFramesLostDueToOam.setReference("[802.3ah], 30.3.6.1.46.")
if mibBuilder.loadTexts:
    cdot3OamFramesLostDueToOam.setDescription("A count of the number of frames that were dropped by the OAM multiplexer. Since the OAM multiplexer has multiple inputs and a single output, there may be cases where frames are dropped due to transmit resource contention. This counter is incremented whenever a frame is dropped by the OAM layer. Note that any Ethernet frame, not just OAMPDUs, may be dropped by the OAM layer. This can occur when an OAMPDU takes precedence over a 'normal' frame resulting in the 'normal' frame being dropped. When this counter is incremented, no other counters in this MIB are incremented. Discontinuities of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of the ifCounterDiscontinuityTime. ")
_Cdot3OamEventConfigTable_Object = MibTable
cdot3OamEventConfigTable = _Cdot3OamEventConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 5)
)
if mibBuilder.loadTexts:
    cdot3OamEventConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamEventConfigTable.setDescription("Ethernet OAM includes the ability to generate and receive Event Notification OAMPDUs to indicate various link problems. This table contains the mechanisms to enable Event Notifications and configure the thresholds to generate the standard Ethernet OAM events. There is one entry in the table for every entry in cdot3OamTable that supports OAM events (where cdot3OamFunctionsSupported includes the eventSupport bit set). The values in the table are maintained across changes to cdot3OamOperStatus. The standard threshold crossing events are: - Errored Symbol Period Event. Generated when the number of symbol errors exceeds a threshold within a given window defined by a number of symbols (for example, 1,000 symbols out of 1,000,000 had errors). - Errored Frame Period Event. Generated when the number of frame errors exceeds a threshold within a given window defined by a number of frames (for example, 10 frames out of 1000 had errors). - Errored Frame Event. Generated when the number of frame errors exceeds a threshold within a given window defined by a period of time (for example, 10 frames in 1 second had errors). - Errored Frame Seconds Summary Event. Generated when the number of errored frame seconds exceeds a threshold within a given time period (for example, 10 errored frame seconds within the last 100 seconds). An errored frame second is defined as a 1 second interval which had >0 frame errors. There are other events (dying gasp, critical events) that are not threshold crossing events but which can be enabled/disabled via this table. ")
_Cdot3OamEventConfigEntry_Object = MibTableRow
cdot3OamEventConfigEntry = _Cdot3OamEventConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 5, 1)
)
cdot3OamEventConfigEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cdot3OamEventConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamEventConfigEntry.setDescription("Entries are automatically created and deleted from this table, and exist whenever the OAM entity supports Ethernet OAM events (as indicated by the eventSupport bit in cdot3OamFunctionsSuppported). Values in the table are maintained across changes to the value of cdot3OamOperStatus. Event configuration controls when the local management entity sends Event Notification OAMPDUs to its OAM peer, and when certain event flags are set or cleared in OAMPDUs. ")
_Cdot3OamErrSymPeriodWindowHi_Type = Unsigned32
_Cdot3OamErrSymPeriodWindowHi_Object = MibTableColumn
cdot3OamErrSymPeriodWindowHi = _Cdot3OamErrSymPeriodWindowHi_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 5, 1, 1),
    _Cdot3OamErrSymPeriodWindowHi_Type()
)
cdot3OamErrSymPeriodWindowHi.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdot3OamErrSymPeriodWindowHi.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamErrSymPeriodWindowHi.setUnits("2^32 symbols")
if mibBuilder.loadTexts:
    cdot3OamErrSymPeriodWindowHi.setReference("[802.3ah], 30.3.6.1.34")
if mibBuilder.loadTexts:
    cdot3OamErrSymPeriodWindowHi.setDescription("The two objects cdot3OamErrSymPeriodWindowHi and cdot3OamErrSymPeriodLo together form an unsigned 64-bit integer representing the number of symbols over which this threshold event is defined. This is defined as cdot3OamErrSymPeriodWindow = ((2^32)*cdot3OamErrSymPeriodWindowHi) + cdot3OamErrSymPeriodWindowLo If cdot3OamErrSymPeriodThreshold symbol errors occur within a window of cdot3OamErrSymPeriodWindow symbols, an Event Notification OAMPDU should be generated with an Errored Symbol Period Event TLV indicating the threshold has been crossed in this window. The default value for cdot3OamErrSymPeriodWindow is the number of symbols in one second for the underlying physical layer. ")
_Cdot3OamErrSymPeriodWindowLo_Type = Unsigned32
_Cdot3OamErrSymPeriodWindowLo_Object = MibTableColumn
cdot3OamErrSymPeriodWindowLo = _Cdot3OamErrSymPeriodWindowLo_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 5, 1, 2),
    _Cdot3OamErrSymPeriodWindowLo_Type()
)
cdot3OamErrSymPeriodWindowLo.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdot3OamErrSymPeriodWindowLo.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamErrSymPeriodWindowLo.setUnits("symbols")
if mibBuilder.loadTexts:
    cdot3OamErrSymPeriodWindowLo.setReference("[802.3ah], 30.3.6.1.34")
if mibBuilder.loadTexts:
    cdot3OamErrSymPeriodWindowLo.setDescription("The two objects cdot3OamErrSymPeriodWindowHi and cdot3OamErrSymPeriodWindowLo together form an unsigned 64-bit integer representing the number of symbols over which this threshold event is defined. This is defined as cdot3OamErrSymPeriodWindow = ((2^32)*cdot3OamErrSymPeriodWindowHi) + cdot3OamErrSymPeriodWindowLo If cdot3OamErrSymPeriodThreshold symbol errors occur within a window of cdot3OamErrSymPeriodWindow symbols, an Event Notification OAMPDU should be generated with an Errored Symbol Period Event TLV indicating the threshold has been crossed in this window. The default value for cdot3OamErrSymPeriodWindow is the number of symbols in one second for the underlying physical layer. ")
_Cdot3OamErrSymPeriodThresholdHi_Type = Unsigned32
_Cdot3OamErrSymPeriodThresholdHi_Object = MibTableColumn
cdot3OamErrSymPeriodThresholdHi = _Cdot3OamErrSymPeriodThresholdHi_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 5, 1, 3),
    _Cdot3OamErrSymPeriodThresholdHi_Type()
)
cdot3OamErrSymPeriodThresholdHi.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdot3OamErrSymPeriodThresholdHi.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamErrSymPeriodThresholdHi.setUnits("2^32 symbols")
if mibBuilder.loadTexts:
    cdot3OamErrSymPeriodThresholdHi.setReference("[802.3ah], 30.3.6.1.34")
if mibBuilder.loadTexts:
    cdot3OamErrSymPeriodThresholdHi.setDescription("The two objects cdot3OamErrSymPeriodThresholdHi and cdot3OamErrSymPeriodThresholdLo together form an unsigned 64-bit integer representing the number of symbol errors that must occur within a given window to cause this event. This is defined as cdot3OamErrSymPeriodThreshold = ((2^32) * cdot3OamErrSymPeriodThresholdHi) + cdot3OamErrSymPeriodThresholdLo If cdot3OamErrSymPeriodThreshold symbol errors occur within a window of cdot3OamErrSymPeriodWindow symbols, an Event Notification OAMPDU should be generated with an Errored Symbol Period Event TLV indicating the threshold has been crossed in this window. The default value for cdot3OamErrSymPeriodThreshold is one symbol errors. If the threshold value is zero, then an Event Notification OAMPDU is sent periodically (at the end of every window). This can be used as an asynchronous notification to the peer OAM entity of the statistics related to this threshold crossing alarm. ")
_Cdot3OamErrSymPeriodThresholdLo_Type = Unsigned32
_Cdot3OamErrSymPeriodThresholdLo_Object = MibTableColumn
cdot3OamErrSymPeriodThresholdLo = _Cdot3OamErrSymPeriodThresholdLo_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 5, 1, 4),
    _Cdot3OamErrSymPeriodThresholdLo_Type()
)
cdot3OamErrSymPeriodThresholdLo.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdot3OamErrSymPeriodThresholdLo.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamErrSymPeriodThresholdLo.setUnits("symbols")
if mibBuilder.loadTexts:
    cdot3OamErrSymPeriodThresholdLo.setReference("[802.3ah], 30.3.6.1.34")
if mibBuilder.loadTexts:
    cdot3OamErrSymPeriodThresholdLo.setDescription("The two objects cdot3OamErrSymPeriodThresholdHi and cdot3OamErrSymPeriodThresholdLo together form an unsigned 64-bit integer representing the number of symbol errors that must occur within a given window to cause this event. This is defined as cdot3OamErrSymPeriodThreshold = ((2^32) * cdot3OamErrSymPeriodThresholdHi) + cdot3OamErrSymPeriodThresholdLo If cdot3OamErrSymPeriodThreshold symbol errors occur within a window of cdot3OamErrSymPeriodWindow symbols, an Event Notification OAMPDU should be generated with an Errored Symbol Period Event TLV indicating the threshold has been crossed in this window. The default value for cdot3OamErrSymPeriodThreshold is one symbol error. If the threshold value is zero, then an Event Notification OAMPDU is sent periodically (at the end of every window). This can be used as an asynchronous notification to the peer OAM entity of the statistics related to this threshold crossing alarm. ")
_Cdot3OamErrSymPeriodEvNotifEnable_Type = TruthValue
_Cdot3OamErrSymPeriodEvNotifEnable_Object = MibTableColumn
cdot3OamErrSymPeriodEvNotifEnable = _Cdot3OamErrSymPeriodEvNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 5, 1, 5),
    _Cdot3OamErrSymPeriodEvNotifEnable_Type()
)
cdot3OamErrSymPeriodEvNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdot3OamErrSymPeriodEvNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamErrSymPeriodEvNotifEnable.setDescription("If true, the OAM entity should send an Event Notification OAMPDU when an Errored Symbol Period Event occurs. By default, this object should have the value true for Ethernet like interfaces that support OAM. If the OAM layer does not support event notifications (as indicated via the cdot3OamFunctionsSupported attribute), this value is ignored. ")
_Cdot3OamErrFramePeriodWindow_Type = Unsigned32
_Cdot3OamErrFramePeriodWindow_Object = MibTableColumn
cdot3OamErrFramePeriodWindow = _Cdot3OamErrFramePeriodWindow_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 5, 1, 6),
    _Cdot3OamErrFramePeriodWindow_Type()
)
cdot3OamErrFramePeriodWindow.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdot3OamErrFramePeriodWindow.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamErrFramePeriodWindow.setUnits("frames")
if mibBuilder.loadTexts:
    cdot3OamErrFramePeriodWindow.setReference("[802.3ah], 30.3.6.1.38")
if mibBuilder.loadTexts:
    cdot3OamErrFramePeriodWindow.setDescription("The number of frames over which the threshold is defined. The default value of the window is the number of minimum size Ethernet frames that can be received over the physical layer in one second. If cdot3OamErrFramePeriodThreshold frame errors occur within a window of cdot3OamErrFramePeriodWindow frames, an Event Notification OAMPDU should be generated with an Errored Frame Period Event TLV indicating the threshold has been crossed in this window. ")
_Cdot3OamErrFramePeriodThreshold_Type = Unsigned32
_Cdot3OamErrFramePeriodThreshold_Object = MibTableColumn
cdot3OamErrFramePeriodThreshold = _Cdot3OamErrFramePeriodThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 5, 1, 7),
    _Cdot3OamErrFramePeriodThreshold_Type()
)
cdot3OamErrFramePeriodThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdot3OamErrFramePeriodThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamErrFramePeriodThreshold.setUnits("frames")
if mibBuilder.loadTexts:
    cdot3OamErrFramePeriodThreshold.setReference("[802.3ah], 30.3.6.1.38")
if mibBuilder.loadTexts:
    cdot3OamErrFramePeriodThreshold.setDescription("The number of frame errors that must occur for this event to be triggered. The default value is one frame error. If the threshold value is zero, then an Event Notification OAMPDU is sent periodically (at the end of every window). This can be used as an asynchronous notification to the peer OAM entity of the statistics related to this threshold crossing alarm. If cdot3OamErrFramePeriodThreshold frame errors occur within a window of cdot3OamErrFramePeriodWindow frames, an Event Notification OAMPDU should be generated with an Errored Frame Period Event TLV indicating the threshold has been crossed in this window. ")
_Cdot3OamErrFramePeriodEvNotifEnable_Type = TruthValue
_Cdot3OamErrFramePeriodEvNotifEnable_Object = MibTableColumn
cdot3OamErrFramePeriodEvNotifEnable = _Cdot3OamErrFramePeriodEvNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 5, 1, 8),
    _Cdot3OamErrFramePeriodEvNotifEnable_Type()
)
cdot3OamErrFramePeriodEvNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdot3OamErrFramePeriodEvNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamErrFramePeriodEvNotifEnable.setDescription("If true, the OAM entity should send an Event Notification OAMPDU when an Errored Frame Period Event occurs. By default, this object should have the value true for Ethernet like interfaces that support OAM. If the OAM layer does not support event notifications (as indicated via the cdot3OamFunctionsSupported attribute), this value is ignored. ")
_Cdot3OamErrFrameWindow_Type = Unsigned32
_Cdot3OamErrFrameWindow_Object = MibTableColumn
cdot3OamErrFrameWindow = _Cdot3OamErrFrameWindow_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 5, 1, 9),
    _Cdot3OamErrFrameWindow_Type()
)
cdot3OamErrFrameWindow.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdot3OamErrFrameWindow.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamErrFrameWindow.setUnits("tenths of a second")
if mibBuilder.loadTexts:
    cdot3OamErrFrameWindow.setReference("[802.3ah], 30.3.6.1.36")
if mibBuilder.loadTexts:
    cdot3OamErrFrameWindow.setDescription("The amount of time (in 100ms increments) over which the threshold is defined. The default value is 10 (1 second). If cdot3OamErrFrameThreshold frame errors occur within a window of cdot3OamErrFrameWindow seconds (measured in tenths of seconds), an Event Notification OAMPDU should be generated with an Errored Frame Event TLV indicating the threshold has been crossed in this window. ")
_Cdot3OamErrFrameThreshold_Type = Unsigned32
_Cdot3OamErrFrameThreshold_Object = MibTableColumn
cdot3OamErrFrameThreshold = _Cdot3OamErrFrameThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 5, 1, 10),
    _Cdot3OamErrFrameThreshold_Type()
)
cdot3OamErrFrameThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdot3OamErrFrameThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamErrFrameThreshold.setUnits("frames")
if mibBuilder.loadTexts:
    cdot3OamErrFrameThreshold.setReference("[802.3ah], 30.3.6.1.36")
if mibBuilder.loadTexts:
    cdot3OamErrFrameThreshold.setDescription("The number of frame errors that must occur for this event to be triggered. The default value is one frame error. If the threshold value is zero, then an Event Notification OAMPDU is sent periodically (at the end of every window). This can be used as an asynchronous notification to the peer OAM entity of the statistics related to this threshold crossing alarm. If cdot3OamErrFrameThreshold frame errors occur within a window of cdot3OamErrFrameWindow (in tenths of seconds), an Event Notification OAMPDU should be generated with an Errored Frame Event TLV indicating the threshold has been crossed in this window. ")
_Cdot3OamErrFrameEvNotifEnable_Type = TruthValue
_Cdot3OamErrFrameEvNotifEnable_Object = MibTableColumn
cdot3OamErrFrameEvNotifEnable = _Cdot3OamErrFrameEvNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 5, 1, 11),
    _Cdot3OamErrFrameEvNotifEnable_Type()
)
cdot3OamErrFrameEvNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdot3OamErrFrameEvNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamErrFrameEvNotifEnable.setDescription("If true, the OAM entity should send an Event Notification OAMPDU when an Errored Frame Event occurs. By default, this object should have the value true for Ethernet like interfaces that support OAM. If the OAM layer does not support event notifications (as indicated via the cdot3OamFunctionsSupported attribute), this value is ignored. ")


class _Cdot3OamErrFrameSecsSummaryWindow_Type(Integer32):
    """Custom type cdot3OamErrFrameSecsSummaryWindow based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(100, 9000),
    )


_Cdot3OamErrFrameSecsSummaryWindow_Type.__name__ = "Integer32"
_Cdot3OamErrFrameSecsSummaryWindow_Object = MibTableColumn
cdot3OamErrFrameSecsSummaryWindow = _Cdot3OamErrFrameSecsSummaryWindow_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 5, 1, 12),
    _Cdot3OamErrFrameSecsSummaryWindow_Type()
)
cdot3OamErrFrameSecsSummaryWindow.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdot3OamErrFrameSecsSummaryWindow.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamErrFrameSecsSummaryWindow.setUnits("tenths of a second")
if mibBuilder.loadTexts:
    cdot3OamErrFrameSecsSummaryWindow.setReference("[802.3ah], 30.3.6.1.40")
if mibBuilder.loadTexts:
    cdot3OamErrFrameSecsSummaryWindow.setDescription("The amount of time (in 100ms intervals) over which the threshold is defined. The default value is 100 (10 seconds). If cdot3OamErrFrameSecsSummaryThreshold frame errors occur within a window of cdot3OamErrFrameSecsSummaryWindow (in tenths of seconds), an Event Notification OAMPDU should be generated with an Errored Frame Seconds Summary Event TLV indicating the threshold has been crossed in this window. ")


class _Cdot3OamErrFrameSecsSummaryThreshold_Type(Integer32):
    """Custom type cdot3OamErrFrameSecsSummaryThreshold based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 900),
    )


_Cdot3OamErrFrameSecsSummaryThreshold_Type.__name__ = "Integer32"
_Cdot3OamErrFrameSecsSummaryThreshold_Object = MibTableColumn
cdot3OamErrFrameSecsSummaryThreshold = _Cdot3OamErrFrameSecsSummaryThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 5, 1, 13),
    _Cdot3OamErrFrameSecsSummaryThreshold_Type()
)
cdot3OamErrFrameSecsSummaryThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdot3OamErrFrameSecsSummaryThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamErrFrameSecsSummaryThreshold.setUnits("errored frame seconds")
if mibBuilder.loadTexts:
    cdot3OamErrFrameSecsSummaryThreshold.setReference("[802.3ah], 30.3.6.1.40")
if mibBuilder.loadTexts:
    cdot3OamErrFrameSecsSummaryThreshold.setDescription("The number of errored frame seconds that must occur for this event to be triggered. The default value is one errored frame second. If the threshold value is zero, then an Event Notification OAMPDU is sent periodically (at the end of every window). This can be used as an asynchronous notification to the peer OAM entity of the statistics related to this threshold crossing alarm. If cdot3OamErrFrameSecsSummaryThreshold frame errors occur within a window of cdot3OamErrFrameSecsSummaryWindow (in tenths of seconds), an Event Notification OAMPDU should be generated with an Errored Frame Seconds Summary Event TLV indicating the threshold has been crossed in this window. ")
_Cdot3OamErrFrameSecsEvNotifEnable_Type = TruthValue
_Cdot3OamErrFrameSecsEvNotifEnable_Object = MibTableColumn
cdot3OamErrFrameSecsEvNotifEnable = _Cdot3OamErrFrameSecsEvNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 5, 1, 14),
    _Cdot3OamErrFrameSecsEvNotifEnable_Type()
)
cdot3OamErrFrameSecsEvNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdot3OamErrFrameSecsEvNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamErrFrameSecsEvNotifEnable.setDescription("If true, the local OAM entity should send an Event Notification OAMPDU when an Errored Frame Seconds Event occurs. By default, this object should have the value true for Ethernet like interfaces that support OAM. If the OAM layer does not support event notifications (as indicated via the cdot3OamFunctionsSupported attribute), this value is ignored. ")
_Cdot3OamDyingGaspEnable_Type = TruthValue
_Cdot3OamDyingGaspEnable_Object = MibTableColumn
cdot3OamDyingGaspEnable = _Cdot3OamDyingGaspEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 5, 1, 15),
    _Cdot3OamDyingGaspEnable_Type()
)
cdot3OamDyingGaspEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdot3OamDyingGaspEnable.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamDyingGaspEnable.setDescription("If true, the local OAM entity should attempt to indicate a dying gasp via the OAMPDU flags field to its peer OAM entity when a dying gasp event occurs. The exact definition of a dying gasp event is implementation dependent. If the system does not support dying gasp capability, setting this object has no effect, and reading the object should always result in 'false'. By default, this object should have the value true for Ethernet like interfaces that support OAM. If the OAM layer does not support event notifications (as indicated via the cdot3OamFunctionsSupported attribute), this value is ignored. ")
_Cdot3OamCriticalEventEnable_Type = TruthValue
_Cdot3OamCriticalEventEnable_Object = MibTableColumn
cdot3OamCriticalEventEnable = _Cdot3OamCriticalEventEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 5, 1, 16),
    _Cdot3OamCriticalEventEnable_Type()
)
cdot3OamCriticalEventEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdot3OamCriticalEventEnable.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamCriticalEventEnable.setDescription("If true, the local OAM entity should attempt to indicate a critical event via the OAMPDU flags to its peer OAM entity when a critical event occurs. The exact definition of a critical event is implementation dependent. If the system does not support critical event capability, setting this object has no effect, and reading the object should always result in 'false'. By default, this object should have the value true for Ethernet like interfaces that support OAM. If the OAM layer does not support event notifications (as indicated via the cdot3OamFunctionsSupported attribute), this value is ignored. ")
_Cdot3OamEventLogTable_Object = MibTable
cdot3OamEventLogTable = _Cdot3OamEventLogTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 6)
)
if mibBuilder.loadTexts:
    cdot3OamEventLogTable.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamEventLogTable.setDescription("This table records a history of the events that have occurred at the Ethernet OAM level. These events can include locally detected events, which may result in locally generated OAMPDUs, and remotely detected events, which are detected by the OAM peer entity and signaled to the local entity via Ethernet OAM. Ethernet OAM events can be signaled by Event Notification OAMPDUs or by the flags field in any OAMPDU. This table contains both threshold crossing events and non-threshold crossing events. The parameters for the threshold window, threshold value, and actual value (cdot3OamEventLogWindowXX, cdot3OamEventLogThresholdXX, cdot3OamEventLogValue) are only applicable to threshold crossing events, and are returned as all F's (2^32 - 1) for non-threshold crossing events. Entries in the table are automatically created when such events are detected. The size of the table is implementation dependent. When the table reaches its maximum size, older entries are automatically deleted to make room for newer entries. ")
_Cdot3OamEventLogEntry_Object = MibTableRow
cdot3OamEventLogEntry = _Cdot3OamEventLogEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 6, 1)
)
cdot3OamEventLogEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-DOT3-OAM-MIB", "cdot3OamEventLogIndex"),
)
if mibBuilder.loadTexts:
    cdot3OamEventLogEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamEventLogEntry.setDescription("An entry in the cdot3OamEventLogTable. Entries are automatically created whenever Ethernet OAM events occur at the local OAM entity, and when Event Notification OAMPDUs are received at the local OAM entity (indicating events have occurred at the peer OAM entity). The size of the table is implementation dependent, but when the table becomes full, older events are automatically deleted to make room for newer events. The table index cdot3OamEventLogIndex increments for each new entry, and when the maximum value is reached the value restarts at zero. ")
_Cdot3OamEventLogIndex_Type = Unsigned32
_Cdot3OamEventLogIndex_Object = MibTableColumn
cdot3OamEventLogIndex = _Cdot3OamEventLogIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 6, 1, 1),
    _Cdot3OamEventLogIndex_Type()
)
cdot3OamEventLogIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdot3OamEventLogIndex.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamEventLogIndex.setDescription("An arbitrary integer for identifying individual events within the event log. ")
_Cdot3OamEventLogTimestamp_Type = TimeStamp
_Cdot3OamEventLogTimestamp_Object = MibTableColumn
cdot3OamEventLogTimestamp = _Cdot3OamEventLogTimestamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 6, 1, 2),
    _Cdot3OamEventLogTimestamp_Type()
)
cdot3OamEventLogTimestamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdot3OamEventLogTimestamp.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamEventLogTimestamp.setDescription("The value of sysUpTime at the time of the logged event. For locally generated events, the time of the event can be accurately retrieved from sysUpTime. For remotely generated events, the time of the event is indicated by the reception of the Event Notification OAMPDU indicating the event occurred on the peer. A system may attempt to adjust the timestamp value to more accurately reflect the time of the event at the peer OAM entity by using other information, such as that found in the timestamp found of the Event Notification TLVs, which provides an indication of the relative time between events at the peer entity. ")
_Cdot3OamEventLogOui_Type = Cdot3Oui
_Cdot3OamEventLogOui_Object = MibTableColumn
cdot3OamEventLogOui = _Cdot3OamEventLogOui_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 6, 1, 3),
    _Cdot3OamEventLogOui_Type()
)
cdot3OamEventLogOui.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdot3OamEventLogOui.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamEventLogOui.setDescription("The OUI of the entity defining the object type. All IEEE 802.3 defined events (as appearing in [802.3ah] except for the Organizationally Unique Event TLVs) use the IEEE 802.3 OUI of 0x0180C2. Organizations defining their own Event Notification TLVs include their OUI in the Event Notification TLV which gets reflected here. ")
_Cdot3OamEventLogType_Type = Unsigned32
_Cdot3OamEventLogType_Object = MibTableColumn
cdot3OamEventLogType = _Cdot3OamEventLogType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 6, 1, 4),
    _Cdot3OamEventLogType_Type()
)
cdot3OamEventLogType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdot3OamEventLogType.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamEventLogType.setReference("[802.3ah], 30.3.6.1.10 and 57.5.3.")
if mibBuilder.loadTexts:
    cdot3OamEventLogType.setDescription("The type of event that generated this entry in the event log. When the OUI is the IEEE 802.3 OUI of 0x0180C2, the following event types are defined: erroredSymbolEvent(1), erroredFramePeriodEvent (2), erroredFrameEvent(3), erroredFrameSecondsEvent(4), linkFault(256), dyingGaspEvent(257), criticalLinkEvent(258) The first four are considered threshold crossing events as they are generated when a metric exceeds a given value within a specified window. The other three are not threshold crossing events. When the OUI is not 71874 (0x0180C2 in hex), then some other organization has defined the event space. If event subtyping is known to the implementation, it may be reflected here. Otherwise, this value should return all Fs (2^32 - 1). ")


class _Cdot3OamEventLogLocation_Type(Integer32):
    """Custom type cdot3OamEventLogLocation based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("local", 1),
          ("remote", 2))
    )


_Cdot3OamEventLogLocation_Type.__name__ = "Integer32"
_Cdot3OamEventLogLocation_Object = MibTableColumn
cdot3OamEventLogLocation = _Cdot3OamEventLogLocation_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 6, 1, 5),
    _Cdot3OamEventLogLocation_Type()
)
cdot3OamEventLogLocation.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdot3OamEventLogLocation.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamEventLogLocation.setDescription("Whether this event occurred locally (local(1)), or was received from the OAM peer via Ethernet OAM (remote(2)). ")
_Cdot3OamEventLogWindowHi_Type = Unsigned32
_Cdot3OamEventLogWindowHi_Object = MibTableColumn
cdot3OamEventLogWindowHi = _Cdot3OamEventLogWindowHi_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 6, 1, 6),
    _Cdot3OamEventLogWindowHi_Type()
)
cdot3OamEventLogWindowHi.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdot3OamEventLogWindowHi.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamEventLogWindowHi.setReference("[802.3ah], 30.3.6.1.37 and 57.5.3.2.")
if mibBuilder.loadTexts:
    cdot3OamEventLogWindowHi.setDescription("If the event represents a threshold crossing event, the two objects cdot3OamEventWindowHi and cdot3OamEventWindowLo form an unsigned 64-bit integer yielding the window over which the value was measured for the threshold crossing event (for example, 5, when 11 occurrences happened in 5 seconds while the threshold was 10). The two objects are combined as: cdot3OamEventLogWindow = ((2^32) * cdot3OamEventLogWindowHi) + cdot3OamEventLogWindowLo Otherwise, this value is returned as all F's (2^32 - 1) and adds no useful information. ")
_Cdot3OamEventLogWindowLo_Type = Unsigned32
_Cdot3OamEventLogWindowLo_Object = MibTableColumn
cdot3OamEventLogWindowLo = _Cdot3OamEventLogWindowLo_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 6, 1, 7),
    _Cdot3OamEventLogWindowLo_Type()
)
cdot3OamEventLogWindowLo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdot3OamEventLogWindowLo.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamEventLogWindowLo.setReference("[802.3ah], 30.3.6.1.37 and 57.5.3.2.")
if mibBuilder.loadTexts:
    cdot3OamEventLogWindowLo.setDescription("If the event represents a threshold crossing event, the two objects cdot3OamEventWindowHi and cdot3OamEventWindowLo form an unsigned 64-bit integer yielding the window over which the value was measured for the threshold crossing event (for example, 5, when 11 occurrences happened in 5 seconds while the threshold was 10). The two objects are combined as: cdot3OamEventLogWindow = ((2^32) * cdot3OamEventLogWindowHi) + cdot3OamEventLogWindowLo Otherwise, this value is returned as all F's (2^32 - 1) and adds no useful information. ")
_Cdot3OamEventLogThresholdHi_Type = Unsigned32
_Cdot3OamEventLogThresholdHi_Object = MibTableColumn
cdot3OamEventLogThresholdHi = _Cdot3OamEventLogThresholdHi_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 6, 1, 8),
    _Cdot3OamEventLogThresholdHi_Type()
)
cdot3OamEventLogThresholdHi.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdot3OamEventLogThresholdHi.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamEventLogThresholdHi.setReference("[802.3ah], 30.3.6.1.37 and 57.5.3.2.")
if mibBuilder.loadTexts:
    cdot3OamEventLogThresholdHi.setDescription("If the event represents a threshold crossing event, the two objects cdot3OamEventThresholdHi and cdot3OamEventThresholdLo form an unsigned 64-bit integer yielding the value that was crossed for the threshold crossing event (for example, 10, when 11 occurrences happened in 5 seconds while the threshold was 10). The two objects are combined as: cdot3OamEventLogThreshold = ((2^32) * cdot3OamEventLogThresholdHi) + cdot3OamEventLogThresholdLo Otherwise, this value is returned as all F's (2^32 -1) and adds no useful information. ")
_Cdot3OamEventLogThresholdLo_Type = Unsigned32
_Cdot3OamEventLogThresholdLo_Object = MibTableColumn
cdot3OamEventLogThresholdLo = _Cdot3OamEventLogThresholdLo_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 6, 1, 9),
    _Cdot3OamEventLogThresholdLo_Type()
)
cdot3OamEventLogThresholdLo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdot3OamEventLogThresholdLo.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamEventLogThresholdLo.setReference("[802.3ah], 30.3.6.1.37 and 57.5.3.2.")
if mibBuilder.loadTexts:
    cdot3OamEventLogThresholdLo.setDescription("If the event represents a threshold crossing event, the two objects cdot3OamEventThresholdHi and cdot3OamEventThresholdLo form an unsigned 64-bit integer yielding the value that was crossed for the threshold crossing event (for example, 10, when 11 occurrences happened in 5 seconds while the threshold was 10). The two objects are combined as: cdot3OamEventLogThreshold = ((2^32) * cdot3OamEventLogThresholdHi) + cdot3OamEventLogThresholdLo Otherwise, this value is returned as all F's (2^32 - 1) and adds no useful information. ")
_Cdot3OamEventLogValue_Type = CounterBasedGauge64
_Cdot3OamEventLogValue_Object = MibTableColumn
cdot3OamEventLogValue = _Cdot3OamEventLogValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 6, 1, 10),
    _Cdot3OamEventLogValue_Type()
)
cdot3OamEventLogValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdot3OamEventLogValue.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamEventLogValue.setReference("[802.3ah], 30.3.6.1.37 and 57.5.3.2.")
if mibBuilder.loadTexts:
    cdot3OamEventLogValue.setDescription("If the event represents a threshold crossing event, this value indicates the value of the parameter within the given window that generated this event (for example, 11, when 11 occurrences happened in 5 seconds while the threshold was 10). Otherwise, this value is returned as all F's (2^64 - 1) and adds no useful information. ")
_Cdot3OamEventLogRunningTotal_Type = CounterBasedGauge64
_Cdot3OamEventLogRunningTotal_Object = MibTableColumn
cdot3OamEventLogRunningTotal = _Cdot3OamEventLogRunningTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 6, 1, 11),
    _Cdot3OamEventLogRunningTotal_Type()
)
cdot3OamEventLogRunningTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdot3OamEventLogRunningTotal.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamEventLogRunningTotal.setReference("[802.3ah], 30.3.6.1.37 and 57.5.3.2.")
if mibBuilder.loadTexts:
    cdot3OamEventLogRunningTotal.setDescription("Each Event Notification TLV contains a running total of the number of times an event has occurred, as well as the number of times an Event Notification for the event has been transmitted. For non-threshold crossing events, the number of events (cdot3OamLogRunningTotal) and the number of resultant Event Notifications (cdot3OamLogEventTotal) should be identical. For threshold crossing events, since multiple occurrences may be required to cross the threshold, these values are likely different. This value represents the total number of times this event has happened since the last reset (for example, 3253, when 3253 symbol errors have occurred since the last reset, which has resulted in 51 symbol error threshold crossing events since the last reset). ")
_Cdot3OamEventLogEventTotal_Type = Unsigned32
_Cdot3OamEventLogEventTotal_Object = MibTableColumn
cdot3OamEventLogEventTotal = _Cdot3OamEventLogEventTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 1, 6, 1, 12),
    _Cdot3OamEventLogEventTotal_Type()
)
cdot3OamEventLogEventTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdot3OamEventLogEventTotal.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamEventLogEventTotal.setReference("[802.3ah], 30.3.6.1.37 and 57.5.3.2.")
if mibBuilder.loadTexts:
    cdot3OamEventLogEventTotal.setDescription("Each Event Notification TLV contains a running total of the number of times an event has occurred, as well as the number of times an Event Notification for the event has been transmitted. For non-threshold crossing events, the number of events (cdot3OamLogRunningTotal) and the number of resultant Event Notifications (cdot3OamLogEventTotal) should be identical. For threshold crossing events, since multiple occurrences may be required to cross the threshold, these values are likely different. This value represents the total number of times one or more of these occurrences have resulted in an Event Notification (for example, 51 when 3253 symbol errors have occurred since the last reset, which has resulted in 51 symbol error threshold crossing events since the last reset). ")
_Cdot3OamConformance_ObjectIdentity = ObjectIdentity
cdot3OamConformance = _Cdot3OamConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 2)
)
_Cdot3OamGroups_ObjectIdentity = ObjectIdentity
cdot3OamGroups = _Cdot3OamGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 2, 1)
)
_Cdot3OamCompliances_ObjectIdentity = ObjectIdentity
cdot3OamCompliances = _Cdot3OamCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 2, 2)
)

# Managed Objects groups

cdot3OamControlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 2, 1, 1)
)
cdot3OamControlGroup.setObjects(
      *(("CISCO-DOT3-OAM-MIB", "cdot3OamAdminState"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamOperStatus"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamMode"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamMaxOamPduSize"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamConfigRevision"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamFunctionsSupported"))
)
if mibBuilder.loadTexts:
    cdot3OamControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamControlGroup.setDescription("A collection of objects providing the abilities, configuration, and status of an Ethernet OAM entity. ")

cdot3OamPeerGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 2, 1, 2)
)
cdot3OamPeerGroup.setObjects(
      *(("CISCO-DOT3-OAM-MIB", "cdot3OamPeerMacAddress"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamPeerVendorOui"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamPeerVendorInfo"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamPeerMode"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamPeerFunctionsSupported"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamPeerMaxOamPduSize"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamPeerConfigRevision"))
)
if mibBuilder.loadTexts:
    cdot3OamPeerGroup.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamPeerGroup.setDescription("A collection of objects providing the abilities, configuration, and status of a peer Ethernet OAM entity. ")

cdot3OamStatsBaseGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 2, 1, 3)
)
cdot3OamStatsBaseGroup.setObjects(
      *(("CISCO-DOT3-OAM-MIB", "cdot3OamInformationTx"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamInformationRx"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamUniqueEventNotificationTx"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamUniqueEventNotificationRx"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamDuplicateEventNotificationTx"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamDuplicateEventNotificationRx"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamLoopbackControlTx"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamLoopbackControlRx"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamVariableRequestTx"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamVariableRequestRx"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamVariableResponseTx"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamVariableResponseRx"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamOrgSpecificTx"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamOrgSpecificRx"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamUnsupportedCodesTx"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamUnsupportedCodesRx"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamFramesLostDueToOam"))
)
if mibBuilder.loadTexts:
    cdot3OamStatsBaseGroup.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamStatsBaseGroup.setDescription("A collection of objects providing the statistics for the number of various transmit and receive events for OAM on an Ethernet like interface. Note that all of these counters must be supported even if the related function (as described in cdot3OamFunctionsSupported) is not supported. ")

cdot3OamLoopbackGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 2, 1, 4)
)
cdot3OamLoopbackGroup.setObjects(
      *(("CISCO-DOT3-OAM-MIB", "cdot3OamLoopbackStatus"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamLoopbackIgnoreRx"))
)
if mibBuilder.loadTexts:
    cdot3OamLoopbackGroup.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamLoopbackGroup.setDescription("A collection of objects for controlling the OAM remote loopback function. ")

cdot3OamErrSymbolPeriodEventGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 2, 1, 5)
)
cdot3OamErrSymbolPeriodEventGroup.setObjects(
      *(("CISCO-DOT3-OAM-MIB", "cdot3OamErrSymPeriodWindowHi"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamErrSymPeriodWindowLo"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamErrSymPeriodThresholdHi"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamErrSymPeriodThresholdLo"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamErrSymPeriodEvNotifEnable"))
)
if mibBuilder.loadTexts:
    cdot3OamErrSymbolPeriodEventGroup.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamErrSymbolPeriodEventGroup.setDescription("A collection of objects for configuring the thresholds for an Errored Symbol Period Event. Each [802.3ah] defined Event Notification TLV has its own conformance group because each event can be implemented independently of any other. ")

cdot3OamErrFramePeriodEventGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 2, 1, 6)
)
cdot3OamErrFramePeriodEventGroup.setObjects(
      *(("CISCO-DOT3-OAM-MIB", "cdot3OamErrFramePeriodWindow"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamErrFramePeriodThreshold"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamErrFramePeriodEvNotifEnable"))
)
if mibBuilder.loadTexts:
    cdot3OamErrFramePeriodEventGroup.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamErrFramePeriodEventGroup.setDescription("A collection of objects for configuring the thresholds for an Errored Frame Period Event. Each [802.3ah] defined Event Notification TLV has its own conformance group because each event can be implemented independently of any other. ")

cdot3OamErrFrameEventGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 2, 1, 7)
)
cdot3OamErrFrameEventGroup.setObjects(
      *(("CISCO-DOT3-OAM-MIB", "cdot3OamErrFrameWindow"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamErrFrameThreshold"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamErrFrameEvNotifEnable"))
)
if mibBuilder.loadTexts:
    cdot3OamErrFrameEventGroup.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamErrFrameEventGroup.setDescription("A collection of objects for configuring the thresholds for an Errored Frame Event. Each [802.3ah] defined Event Notification TLV has its own conformance group because each event can be implemented independently of any other. ")

cdot3OamErrFrameSecsSummaryEventGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 2, 1, 8)
)
cdot3OamErrFrameSecsSummaryEventGroup.setObjects(
      *(("CISCO-DOT3-OAM-MIB", "cdot3OamErrFrameSecsSummaryWindow"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamErrFrameSecsSummaryThreshold"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamErrFrameSecsEvNotifEnable"))
)
if mibBuilder.loadTexts:
    cdot3OamErrFrameSecsSummaryEventGroup.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamErrFrameSecsSummaryEventGroup.setDescription("A collection of objects for configuring the thresholds for an Errored Frame Seconds Summary Event. Each [802.3ah] defined Event Notification TLV has its own conformance group because each event can be implemented independently of any other. ")

cdot3OamFlagEventGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 2, 1, 9)
)
cdot3OamFlagEventGroup.setObjects(
      *(("CISCO-DOT3-OAM-MIB", "cdot3OamDyingGaspEnable"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamCriticalEventEnable"))
)
if mibBuilder.loadTexts:
    cdot3OamFlagEventGroup.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamFlagEventGroup.setDescription("A collection of objects for configuring the sending OAMPDUs with the critical event flag or dying gasp flag enabled. ")

cdot3OamEventLogGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 2, 1, 10)
)
cdot3OamEventLogGroup.setObjects(
      *(("CISCO-DOT3-OAM-MIB", "cdot3OamEventLogTimestamp"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamEventLogOui"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamEventLogType"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamEventLogLocation"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamEventLogWindowHi"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamEventLogWindowLo"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamEventLogThresholdHi"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamEventLogThresholdLo"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamEventLogValue"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamEventLogRunningTotal"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamEventLogEventTotal"))
)
if mibBuilder.loadTexts:
    cdot3OamEventLogGroup.setStatus("current")
if mibBuilder.loadTexts:
    cdot3OamEventLogGroup.setDescription("A collection of objects for configuring the thresholds for an Errored Frame Seconds Summary Event and maintaining the event information. ")


# Notification objects

cdot3OamThresholdEvent = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 0, 1)
)
cdot3OamThresholdEvent.setObjects(
      *(("CISCO-DOT3-OAM-MIB", "cdot3OamEventLogTimestamp"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamEventLogOui"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamEventLogType"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamEventLogLocation"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamEventLogWindowHi"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamEventLogWindowLo"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamEventLogThresholdHi"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamEventLogThresholdLo"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamEventLogValue"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamEventLogRunningTotal"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamEventLogEventTotal"))
)
if mibBuilder.loadTexts:
    cdot3OamThresholdEvent.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cdot3OamThresholdEvent.setDescription("A cdot3OamThresholdEvent notification is sent when a local or remote threshold crossing event is detected. A local threshold crossing event is detected by the local entity, while a remote threshold crossing event is detected by the reception of an Ethernet OAM Event Notification OAMPDU indicating a threshold event. This notification should not be sent more than once per second. The OAM entity can be derived from extracting the ifIndex from the variable bindings. The objects in the notification correspond to the values in a row instance of in the cdot3OamEventLogTable. The management entity should periodically check cdot3OamEventLogTable to detect any missed events.")

cdot3OamNonThresholdEvent = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 0, 2)
)
cdot3OamNonThresholdEvent.setObjects(
      *(("CISCO-DOT3-OAM-MIB", "cdot3OamEventLogTimestamp"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamEventLogOui"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamEventLogType"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamEventLogLocation"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamEventLogEventTotal"))
)
if mibBuilder.loadTexts:
    cdot3OamNonThresholdEvent.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cdot3OamNonThresholdEvent.setDescription("A cdot3OamNonThresholdEvent notification is sent when a local or remote non-threshold crossing event is detected. A local event is detected by the local entity, while a remote event is detected by the reception of an Ethernet OAM Event Notification OAMPDU indicating a non-threshold crossing event. This notification should not be sent more than once per second. The OAM entity can be derived from extracting the ifIndex from the variable bindings. The objects in the notification correspond to the values in a row instance of the cdot3OamEventLogTable. The management entity should periodically check cdot3OamEventLogTable to detect any missed events.")


# Notifications groups

cdot3OamNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 2, 1, 11)
)
cdot3OamNotificationGroup.setObjects(
      *(("CISCO-DOT3-OAM-MIB", "cdot3OamThresholdEvent"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamNonThresholdEvent"))
)
if mibBuilder.loadTexts:
    cdot3OamNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cdot3OamNotificationGroup.setDescription("A collection of notifications used by Ethernet OAM to signal to a management entity that local or remote events have occurred on a specified Ethernet link. ")


# Agent capabilities


# Module compliance

cdot3OamCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 136, 2, 2, 1)
)
cdot3OamCompliance.setObjects(
      *(("CISCO-DOT3-OAM-MIB", "cdot3OamControlGroup"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamPeerGroup"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamStatsBaseGroup"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamLoopbackGroup"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamErrSymbolPeriodEventGroup"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamErrFramePeriodEventGroup"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamErrFrameEventGroup"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamErrFrameSecsSummaryEventGroup"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamFlagEventGroup"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamEventLogGroup"),
        ("CISCO-DOT3-OAM-MIB", "cdot3OamNotificationGroup"))
)
if mibBuilder.loadTexts:
    cdot3OamCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cdot3OamCompliance.setDescription("The compliance statement for managed entities supporting OAM on Ethernet like interfaces. ")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-DOT3-OAM-MIB",
    **{"Cdot3Oui": Cdot3Oui,
       "cdot3OamMIB": cdot3OamMIB,
       "cdot3OamNotifications": cdot3OamNotifications,
       "cdot3OamThresholdEvent": cdot3OamThresholdEvent,
       "cdot3OamNonThresholdEvent": cdot3OamNonThresholdEvent,
       "cdot3OamObjects": cdot3OamObjects,
       "cdot3OamTable": cdot3OamTable,
       "cdot3OamEntry": cdot3OamEntry,
       "cdot3OamAdminState": cdot3OamAdminState,
       "cdot3OamOperStatus": cdot3OamOperStatus,
       "cdot3OamMode": cdot3OamMode,
       "cdot3OamMaxOamPduSize": cdot3OamMaxOamPduSize,
       "cdot3OamConfigRevision": cdot3OamConfigRevision,
       "cdot3OamFunctionsSupported": cdot3OamFunctionsSupported,
       "cdot3OamPeerTable": cdot3OamPeerTable,
       "cdot3OamPeerEntry": cdot3OamPeerEntry,
       "cdot3OamPeerMacAddress": cdot3OamPeerMacAddress,
       "cdot3OamPeerVendorOui": cdot3OamPeerVendorOui,
       "cdot3OamPeerVendorInfo": cdot3OamPeerVendorInfo,
       "cdot3OamPeerMode": cdot3OamPeerMode,
       "cdot3OamPeerMaxOamPduSize": cdot3OamPeerMaxOamPduSize,
       "cdot3OamPeerConfigRevision": cdot3OamPeerConfigRevision,
       "cdot3OamPeerFunctionsSupported": cdot3OamPeerFunctionsSupported,
       "cdot3OamLoopbackTable": cdot3OamLoopbackTable,
       "cdot3OamLoopbackEntry": cdot3OamLoopbackEntry,
       "cdot3OamLoopbackStatus": cdot3OamLoopbackStatus,
       "cdot3OamLoopbackIgnoreRx": cdot3OamLoopbackIgnoreRx,
       "cdot3OamStatsTable": cdot3OamStatsTable,
       "cdot3OamStatsEntry": cdot3OamStatsEntry,
       "cdot3OamInformationTx": cdot3OamInformationTx,
       "cdot3OamInformationRx": cdot3OamInformationRx,
       "cdot3OamUniqueEventNotificationTx": cdot3OamUniqueEventNotificationTx,
       "cdot3OamUniqueEventNotificationRx": cdot3OamUniqueEventNotificationRx,
       "cdot3OamDuplicateEventNotificationTx": cdot3OamDuplicateEventNotificationTx,
       "cdot3OamDuplicateEventNotificationRx": cdot3OamDuplicateEventNotificationRx,
       "cdot3OamLoopbackControlTx": cdot3OamLoopbackControlTx,
       "cdot3OamLoopbackControlRx": cdot3OamLoopbackControlRx,
       "cdot3OamVariableRequestTx": cdot3OamVariableRequestTx,
       "cdot3OamVariableRequestRx": cdot3OamVariableRequestRx,
       "cdot3OamVariableResponseTx": cdot3OamVariableResponseTx,
       "cdot3OamVariableResponseRx": cdot3OamVariableResponseRx,
       "cdot3OamOrgSpecificTx": cdot3OamOrgSpecificTx,
       "cdot3OamOrgSpecificRx": cdot3OamOrgSpecificRx,
       "cdot3OamUnsupportedCodesTx": cdot3OamUnsupportedCodesTx,
       "cdot3OamUnsupportedCodesRx": cdot3OamUnsupportedCodesRx,
       "cdot3OamFramesLostDueToOam": cdot3OamFramesLostDueToOam,
       "cdot3OamEventConfigTable": cdot3OamEventConfigTable,
       "cdot3OamEventConfigEntry": cdot3OamEventConfigEntry,
       "cdot3OamErrSymPeriodWindowHi": cdot3OamErrSymPeriodWindowHi,
       "cdot3OamErrSymPeriodWindowLo": cdot3OamErrSymPeriodWindowLo,
       "cdot3OamErrSymPeriodThresholdHi": cdot3OamErrSymPeriodThresholdHi,
       "cdot3OamErrSymPeriodThresholdLo": cdot3OamErrSymPeriodThresholdLo,
       "cdot3OamErrSymPeriodEvNotifEnable": cdot3OamErrSymPeriodEvNotifEnable,
       "cdot3OamErrFramePeriodWindow": cdot3OamErrFramePeriodWindow,
       "cdot3OamErrFramePeriodThreshold": cdot3OamErrFramePeriodThreshold,
       "cdot3OamErrFramePeriodEvNotifEnable": cdot3OamErrFramePeriodEvNotifEnable,
       "cdot3OamErrFrameWindow": cdot3OamErrFrameWindow,
       "cdot3OamErrFrameThreshold": cdot3OamErrFrameThreshold,
       "cdot3OamErrFrameEvNotifEnable": cdot3OamErrFrameEvNotifEnable,
       "cdot3OamErrFrameSecsSummaryWindow": cdot3OamErrFrameSecsSummaryWindow,
       "cdot3OamErrFrameSecsSummaryThreshold": cdot3OamErrFrameSecsSummaryThreshold,
       "cdot3OamErrFrameSecsEvNotifEnable": cdot3OamErrFrameSecsEvNotifEnable,
       "cdot3OamDyingGaspEnable": cdot3OamDyingGaspEnable,
       "cdot3OamCriticalEventEnable": cdot3OamCriticalEventEnable,
       "cdot3OamEventLogTable": cdot3OamEventLogTable,
       "cdot3OamEventLogEntry": cdot3OamEventLogEntry,
       "cdot3OamEventLogIndex": cdot3OamEventLogIndex,
       "cdot3OamEventLogTimestamp": cdot3OamEventLogTimestamp,
       "cdot3OamEventLogOui": cdot3OamEventLogOui,
       "cdot3OamEventLogType": cdot3OamEventLogType,
       "cdot3OamEventLogLocation": cdot3OamEventLogLocation,
       "cdot3OamEventLogWindowHi": cdot3OamEventLogWindowHi,
       "cdot3OamEventLogWindowLo": cdot3OamEventLogWindowLo,
       "cdot3OamEventLogThresholdHi": cdot3OamEventLogThresholdHi,
       "cdot3OamEventLogThresholdLo": cdot3OamEventLogThresholdLo,
       "cdot3OamEventLogValue": cdot3OamEventLogValue,
       "cdot3OamEventLogRunningTotal": cdot3OamEventLogRunningTotal,
       "cdot3OamEventLogEventTotal": cdot3OamEventLogEventTotal,
       "cdot3OamConformance": cdot3OamConformance,
       "cdot3OamGroups": cdot3OamGroups,
       "cdot3OamControlGroup": cdot3OamControlGroup,
       "cdot3OamPeerGroup": cdot3OamPeerGroup,
       "cdot3OamStatsBaseGroup": cdot3OamStatsBaseGroup,
       "cdot3OamLoopbackGroup": cdot3OamLoopbackGroup,
       "cdot3OamErrSymbolPeriodEventGroup": cdot3OamErrSymbolPeriodEventGroup,
       "cdot3OamErrFramePeriodEventGroup": cdot3OamErrFramePeriodEventGroup,
       "cdot3OamErrFrameEventGroup": cdot3OamErrFrameEventGroup,
       "cdot3OamErrFrameSecsSummaryEventGroup": cdot3OamErrFrameSecsSummaryEventGroup,
       "cdot3OamFlagEventGroup": cdot3OamFlagEventGroup,
       "cdot3OamEventLogGroup": cdot3OamEventLogGroup,
       "cdot3OamNotificationGroup": cdot3OamNotificationGroup,
       "cdot3OamCompliances": cdot3OamCompliances,
       "cdot3OamCompliance": cdot3OamCompliance}
)
