# SNMP MIB module (CISCO-ITP-DSMR-SMPP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ITP-DSMR-SMPP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:39:28 2026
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

(cgspCLLICode,
 cgspEventSequenceNumber,
 cgspInstNetwork) = mibBuilder.importSymbols(
    "CISCO-ITP-GSP-MIB",
    "cgspCLLICode",
    "cgspEventSequenceNumber",
    "cgspInstNetwork")

(CmlrName,) = mibBuilder.importSymbols(
    "CISCO-ITP-MLR-MIB",
    "CmlrName")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(InetAddress,
 InetAddressType,
 InetPortNumber) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType",
    "InetPortNumber")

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

ciscoItpDsmrSmppMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301)
)
if mibBuilder.loadTexts:
    ciscoItpDsmrSmppMIB.setRevisions(
        ("2005-05-18 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoItpDsmrSmppMIB.setLastUpdated("200505180000Z")
if mibBuilder.loadTexts:
    ciscoItpDsmrSmppMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoItpDsmrSmppMIB.setContactInfo(" Cisco Systems, Inc Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-ss7@cisco.com")
if mibBuilder.loadTexts:
    ciscoItpDsmrSmppMIB.setDescription("The MIB for providing information about Distributed Short Message Routing delivery using Short Message Peer-to-Peer protocol. Acronyms and Terms DSMR Distributed Short Message Routing SMPP Short Message Peer-to-Peer (protocol) SMS Short Message Service UCP Universal Computer Protocol. WRR Weighted Round Robin. A variation of the round robin algorithm that uses server weights to allow uneven distribution of traffic among a set of available servers. ********************************************")


# Types definitions


# TEXTUAL-CONVENTIONS



class CdsmrSmppInactivityTimer(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(1000, 9000000),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention defines the allowed values used to define Inactivity timer used by Short Message Peer-to-Peer session. The value of zero is reserved to indicate that an object has not been set to value and that the default value is to be used."


class CdsmrSmppResponseTimer(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(1000, 10000),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention defines the allowed values used to define response timer ,in milliseconds, used by Short Message Peer-to-Peer session. The value of zero is reserved to indicate that an object has not been set to value and that the default value is to be used."


class CdsmrSmppSendWindow(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(1, 100),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention defines the allowed values used to define send window used by Short Message Peer-to-Peer session. The value of zero is reserved to indicate that an object has not been set to value and that the default value is to be used."


class CdsmrSmppSessionInitTimer(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(500, 120000),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention defines the allowed values used to define session initiation timer used to create Short Message Peer-to-Peer session. The value of zero is reserved to indicate that an object has not been set to value and that the default value is to be used."


class CdsmrSmppBindType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("any", 2),
          ("receiver", 3),
          ("transceiver", 4),
          ("transmitter", 5))
    )

    if mibBuilder.loadTexts:
        description = "List of possible bind types. 'none' : Bind type not specified. 'any' : Allow receipt of any SMPP bind type, send transceiver binds 'receiver' : Receive or send SMPP receiver binds only 'transceiver': Receive or send SMPP transceiver binds only 'transmitter': Receive or send SMPP transmitter binds only"


class CdsmrSmppKeepaliveTimer(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(500, 120000),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention defines the allowed values used to define keep alive timer used by Short Message Peer-to-Peer session. The value of zero is reserved to indicate that an object has not been set to value and that the default value is to be used."


# MIB Managed Objects in the order of their OIDs

_CiscoItpDsmrSmppMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoItpDsmrSmppMIBNotifs = _CiscoItpDsmrSmppMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 0)
)
_CiscoItpDsmrSmppMIBObjects_ObjectIdentity = ObjectIdentity
ciscoItpDsmrSmppMIBObjects = _CiscoItpDsmrSmppMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 1)
)
_CdsmrSmppScalars_ObjectIdentity = ObjectIdentity
cdsmrSmppScalars = _CdsmrSmppScalars_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 1, 0)
)


class _CdsmrSmppSessionStateNotifEnable_Type(TruthValue):
    """Custom type cdsmrSmppSessionStateNotifEnable based on TruthValue"""
    defaultValue = 2


_CdsmrSmppSessionStateNotifEnable_Type.__name__ = "TruthValue"
_CdsmrSmppSessionStateNotifEnable_Object = MibScalar
cdsmrSmppSessionStateNotifEnable = _CdsmrSmppSessionStateNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 1, 0, 1),
    _CdsmrSmppSessionStateNotifEnable_Type()
)
cdsmrSmppSessionStateNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdsmrSmppSessionStateNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrSmppSessionStateNotifEnable.setDescription("A control to enable or disable notifications as follows: 'true' Indicates that the ciscoItpDsmrSmppSessionState notification should be generated.. 'false' Indicates that ciscoItpDsmrSmppSessionState notification generation is disabled.")
_CdsmrSmppProfileTable_Object = MibTable
cdsmrSmppProfileTable = _CdsmrSmppProfileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 1, 2)
)
if mibBuilder.loadTexts:
    cdsmrSmppProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrSmppProfileTable.setDescription("A table that is used to monitor specific information used to configure short message peer-to-peer protocol profile. Entries are added to this table via cdsmrSmppProfileRowStatus in accordance with the RowStatus convention.")
_CdsmrSmppProfileTableEntry_Object = MibTableRow
cdsmrSmppProfileTableEntry = _CdsmrSmppProfileTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 1, 2, 1)
)
cdsmrSmppProfileTableEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
    (0, "CISCO-ITP-DSMR-SMPP-MIB", "cdsmrSmppProfileName"),
)
if mibBuilder.loadTexts:
    cdsmrSmppProfileTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrSmppProfileTableEntry.setDescription("Each entry defines parameter that can be used to default values for sessions.")
_CdsmrSmppProfileName_Type = CmlrName
_CdsmrSmppProfileName_Object = MibTableColumn
cdsmrSmppProfileName = _CdsmrSmppProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 1, 2, 1, 1),
    _CdsmrSmppProfileName_Type()
)
cdsmrSmppProfileName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdsmrSmppProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrSmppProfileName.setDescription("A name used to define a collection of parameters for short message peer-to-peer protocol. A name that is used to identify a unique SMPP profile.")
_CdsmrSmppProfileBindType_Type = CdsmrSmppBindType
_CdsmrSmppProfileBindType_Object = MibTableColumn
cdsmrSmppProfileBindType = _CdsmrSmppProfileBindType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 1, 2, 1, 2),
    _CdsmrSmppProfileBindType_Type()
)
cdsmrSmppProfileBindType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrSmppProfileBindType.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrSmppProfileBindType.setDescription("Specifies allowed types of binds for session.")
_CdsmrSmppProfileInactivityTimer_Type = CdsmrSmppInactivityTimer
_CdsmrSmppProfileInactivityTimer_Object = MibTableColumn
cdsmrSmppProfileInactivityTimer = _CdsmrSmppProfileInactivityTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 1, 2, 1, 3),
    _CdsmrSmppProfileInactivityTimer_Type()
)
cdsmrSmppProfileInactivityTimer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrSmppProfileInactivityTimer.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrSmppProfileInactivityTimer.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cdsmrSmppProfileInactivityTimer.setDescription("This object defines the allowed values used to define inactivity timer used by Short Message Peer-to-Peer session. Indicates the maximum time lapse allowed time between transactions before destination is considered inactive. The value for this object should be two to three times the value specified for the cdsmrSmppProfileKeepaliveTimer object.")
_CdsmrSmppProfileKeepaliveTimer_Type = CdsmrSmppKeepaliveTimer
_CdsmrSmppProfileKeepaliveTimer_Object = MibTableColumn
cdsmrSmppProfileKeepaliveTimer = _CdsmrSmppProfileKeepaliveTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 1, 2, 1, 4),
    _CdsmrSmppProfileKeepaliveTimer_Type()
)
cdsmrSmppProfileKeepaliveTimer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrSmppProfileKeepaliveTimer.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrSmppProfileKeepaliveTimer.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cdsmrSmppProfileKeepaliveTimer.setDescription("This object defines the allowed values used to define keep alive timer used by Short Message Peer-to-Peer session.")
_CdsmrSmppProfileCallingParty_Type = TruthValue
_CdsmrSmppProfileCallingParty_Object = MibTableColumn
cdsmrSmppProfileCallingParty = _CdsmrSmppProfileCallingParty_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 1, 2, 1, 5),
    _CdsmrSmppProfileCallingParty_Type()
)
cdsmrSmppProfileCallingParty.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrSmppProfileCallingParty.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrSmppProfileCallingParty.setDescription("This object is used to indicate presence of optional calling party option.")
_CdsmrSmppProfileResponseTimer_Type = CdsmrSmppResponseTimer
_CdsmrSmppProfileResponseTimer_Object = MibTableColumn
cdsmrSmppProfileResponseTimer = _CdsmrSmppProfileResponseTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 1, 2, 1, 6),
    _CdsmrSmppProfileResponseTimer_Type()
)
cdsmrSmppProfileResponseTimer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrSmppProfileResponseTimer.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrSmppProfileResponseTimer.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cdsmrSmppProfileResponseTimer.setDescription("This object defines the allowed values used to define response timer used by Short Message Peer-to-Peer session. This is the amount of time to wait before retransmitting packet.")
_CdsmrSmppProfileSendWindow_Type = CdsmrSmppSendWindow
_CdsmrSmppProfileSendWindow_Object = MibTableColumn
cdsmrSmppProfileSendWindow = _CdsmrSmppProfileSendWindow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 1, 2, 1, 7),
    _CdsmrSmppProfileSendWindow_Type()
)
cdsmrSmppProfileSendWindow.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrSmppProfileSendWindow.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrSmppProfileSendWindow.setUnits("bytes")
if mibBuilder.loadTexts:
    cdsmrSmppProfileSendWindow.setDescription("This object defines the allowed size of send window used by Short Message Peer-to-Peer session window.")
_CdsmrSmppProfileSessionInitTimer_Type = CdsmrSmppSessionInitTimer
_CdsmrSmppProfileSessionInitTimer_Object = MibTableColumn
cdsmrSmppProfileSessionInitTimer = _CdsmrSmppProfileSessionInitTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 1, 2, 1, 8),
    _CdsmrSmppProfileSessionInitTimer_Type()
)
cdsmrSmppProfileSessionInitTimer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrSmppProfileSessionInitTimer.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrSmppProfileSessionInitTimer.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cdsmrSmppProfileSessionInitTimer.setDescription("This object defines the allowed values used to define session initiation timer used to create Short Message Peer-to-Peer session. This specifies the maximum amount of time to wait for the session Bind to be received.")
_CdsmrSmppProfileRowStatus_Type = RowStatus
_CdsmrSmppProfileRowStatus_Object = MibTableColumn
cdsmrSmppProfileRowStatus = _CdsmrSmppProfileRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 1, 2, 1, 9),
    _CdsmrSmppProfileRowStatus_Type()
)
cdsmrSmppProfileRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrSmppProfileRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrSmppProfileRowStatus.setDescription("The object is used by a management station to create or delete the row entry in cdsmrSmppProfileTable following the RowStatus textual convention.")
_CdsmrSmppSessionTable_Object = MibTable
cdsmrSmppSessionTable = _CdsmrSmppSessionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 1, 3)
)
if mibBuilder.loadTexts:
    cdsmrSmppSessionTable.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrSmppSessionTable.setDescription("A table that is used to collection information on short message peer-to-peer protocol sessions. Entries are added to this table via cdsmrSmppSessionRowStatus in accordance with the RowStatus convention.")
_CdsmrSmppSessionTableEntry_Object = MibTableRow
cdsmrSmppSessionTableEntry = _CdsmrSmppSessionTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 1, 3, 1)
)
cdsmrSmppSessionTableEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
    (0, "CISCO-ITP-DSMR-SMPP-MIB", "cdsmrSmppSessionLocalPortNumber"),
)
if mibBuilder.loadTexts:
    cdsmrSmppSessionTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrSmppSessionTableEntry.setDescription("Each entry defines parameter and state information on short message peer-to-peer protocol sessions.")
_CdsmrSmppSessionLocalPortNumber_Type = InetPortNumber
_CdsmrSmppSessionLocalPortNumber_Object = MibTableColumn
cdsmrSmppSessionLocalPortNumber = _CdsmrSmppSessionLocalPortNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 1, 3, 1, 1),
    _CdsmrSmppSessionLocalPortNumber_Type()
)
cdsmrSmppSessionLocalPortNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdsmrSmppSessionLocalPortNumber.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrSmppSessionLocalPortNumber.setDescription("Local port number used to establish short message peer-to-peer protocol.")
_CdsmrSmppSessionLocalIpAddrType_Type = InetAddressType
_CdsmrSmppSessionLocalIpAddrType_Object = MibTableColumn
cdsmrSmppSessionLocalIpAddrType = _CdsmrSmppSessionLocalIpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 1, 3, 1, 2),
    _CdsmrSmppSessionLocalIpAddrType_Type()
)
cdsmrSmppSessionLocalIpAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrSmppSessionLocalIpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrSmppSessionLocalIpAddrType.setDescription("This object contains the type of the local IP address used to create an session.")
_CdsmrSmppSessionLocalIpAddress_Type = InetAddress
_CdsmrSmppSessionLocalIpAddress_Object = MibTableColumn
cdsmrSmppSessionLocalIpAddress = _CdsmrSmppSessionLocalIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 1, 3, 1, 3),
    _CdsmrSmppSessionLocalIpAddress_Type()
)
cdsmrSmppSessionLocalIpAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrSmppSessionLocalIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrSmppSessionLocalIpAddress.setDescription("This object contains the local IP address used to create the session with the partner of this session.")
_CdsmrSmppSessionDynamicDest_Type = TruthValue
_CdsmrSmppSessionDynamicDest_Object = MibTableColumn
cdsmrSmppSessionDynamicDest = _CdsmrSmppSessionDynamicDest_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 1, 3, 1, 4),
    _CdsmrSmppSessionDynamicDest_Type()
)
cdsmrSmppSessionDynamicDest.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrSmppSessionDynamicDest.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrSmppSessionDynamicDest.setDescription("Indicates whether dynamic destinations are allowed as follows. 'true' - dynamic destination are allowed. 'false' - dynamic destinations are not allowed.")
_CdsmrSmppSessionRowStatus_Type = RowStatus
_CdsmrSmppSessionRowStatus_Object = MibTableColumn
cdsmrSmppSessionRowStatus = _CdsmrSmppSessionRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 1, 3, 1, 5),
    _CdsmrSmppSessionRowStatus_Type()
)
cdsmrSmppSessionRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrSmppSessionRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrSmppSessionRowStatus.setDescription("The object is used by a management station to create or delete the row entry in cdsmrSmppSessionTable following the RowStatus textual convention.")
_CdsmrSmppDestTable_Object = MibTable
cdsmrSmppDestTable = _CdsmrSmppDestTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 1, 4)
)
if mibBuilder.loadTexts:
    cdsmrSmppDestTable.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrSmppDestTable.setDescription("A table that is used to define a collection of information on short message destinations. One or more destination is defined under each session using peer to peer protocol. Entries are added to this table via cdsmrSmppDestRowStatus in accordance with the RowStatus convention.")
_CdsmrSmppDestTableEntry_Object = MibTableRow
cdsmrSmppDestTableEntry = _CdsmrSmppDestTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 1, 4, 1)
)
cdsmrSmppDestTableEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
    (0, "CISCO-ITP-DSMR-SMPP-MIB", "cdsmrSmppSessionLocalPortNumber"),
    (0, "CISCO-ITP-DSMR-SMPP-MIB", "cdsmrSmppDestName"),
)
if mibBuilder.loadTexts:
    cdsmrSmppDestTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrSmppDestTableEntry.setDescription("Each entry defines parameter and state information on short message peer-to-peer protocol destinations.")
_CdsmrSmppDestName_Type = CmlrName
_CdsmrSmppDestName_Object = MibTableColumn
cdsmrSmppDestName = _CdsmrSmppDestName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 1, 4, 1, 1),
    _CdsmrSmppDestName_Type()
)
cdsmrSmppDestName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdsmrSmppDestName.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrSmppDestName.setDescription("A name used to uniquely identify a destination using short message peer-to-peer protocol.")
_CdsmrSmppDestBindType_Type = CdsmrSmppBindType
_CdsmrSmppDestBindType_Object = MibTableColumn
cdsmrSmppDestBindType = _CdsmrSmppDestBindType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 1, 4, 1, 2),
    _CdsmrSmppDestBindType_Type()
)
cdsmrSmppDestBindType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrSmppDestBindType.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrSmppDestBindType.setDescription("Specifies allowed types of binds for session.")
_CdsmrSmppDestInactivityTimer_Type = CdsmrSmppInactivityTimer
_CdsmrSmppDestInactivityTimer_Object = MibTableColumn
cdsmrSmppDestInactivityTimer = _CdsmrSmppDestInactivityTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 1, 4, 1, 3),
    _CdsmrSmppDestInactivityTimer_Type()
)
cdsmrSmppDestInactivityTimer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrSmppDestInactivityTimer.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrSmppDestInactivityTimer.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cdsmrSmppDestInactivityTimer.setDescription("This object defines the allowed values used to define inactivity timer used by Short Message Peer-to-Peer session. Indicates the maximum time lapse allowed between transactions before destination is considered inactive.")
_CdsmrSmppDestKeepaliveTimer_Type = CdsmrSmppKeepaliveTimer
_CdsmrSmppDestKeepaliveTimer_Object = MibTableColumn
cdsmrSmppDestKeepaliveTimer = _CdsmrSmppDestKeepaliveTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 1, 4, 1, 4),
    _CdsmrSmppDestKeepaliveTimer_Type()
)
cdsmrSmppDestKeepaliveTimer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrSmppDestKeepaliveTimer.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrSmppDestKeepaliveTimer.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cdsmrSmppDestKeepaliveTimer.setDescription("This object defines the allowed values used to define keep alive timer used by Short Message Peer-to-Peer session.")
_CdsmrSmppDestCallingParty_Type = TruthValue
_CdsmrSmppDestCallingParty_Object = MibTableColumn
cdsmrSmppDestCallingParty = _CdsmrSmppDestCallingParty_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 1, 4, 1, 5),
    _CdsmrSmppDestCallingParty_Type()
)
cdsmrSmppDestCallingParty.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrSmppDestCallingParty.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrSmppDestCallingParty.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cdsmrSmppDestCallingParty.setDescription("This textual convention is used to indicate presence of optional calling party option.")
_CdsmrSmppDestResponseTimer_Type = CdsmrSmppResponseTimer
_CdsmrSmppDestResponseTimer_Object = MibTableColumn
cdsmrSmppDestResponseTimer = _CdsmrSmppDestResponseTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 1, 4, 1, 6),
    _CdsmrSmppDestResponseTimer_Type()
)
cdsmrSmppDestResponseTimer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrSmppDestResponseTimer.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrSmppDestResponseTimer.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cdsmrSmppDestResponseTimer.setDescription("This object defines the allowed values used to define response timer used by Short Message Peer-to-Peer session. This is the amount of time to wait before retransmitting packet.")
_CdsmrSmppDestSendWindow_Type = CdsmrSmppSendWindow
_CdsmrSmppDestSendWindow_Object = MibTableColumn
cdsmrSmppDestSendWindow = _CdsmrSmppDestSendWindow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 1, 4, 1, 7),
    _CdsmrSmppDestSendWindow_Type()
)
cdsmrSmppDestSendWindow.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrSmppDestSendWindow.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrSmppDestSendWindow.setUnits("bytes")
if mibBuilder.loadTexts:
    cdsmrSmppDestSendWindow.setDescription("This object defines the allowed size of send window used by Short Message Peer-to-Peer session.")
_CdsmrSmppDestSessionInitTimer_Type = CdsmrSmppSessionInitTimer
_CdsmrSmppDestSessionInitTimer_Object = MibTableColumn
cdsmrSmppDestSessionInitTimer = _CdsmrSmppDestSessionInitTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 1, 4, 1, 8),
    _CdsmrSmppDestSessionInitTimer_Type()
)
cdsmrSmppDestSessionInitTimer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrSmppDestSessionInitTimer.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrSmppDestSessionInitTimer.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cdsmrSmppDestSessionInitTimer.setDescription("This object defines the allowed values used to define session initiation timer used to create Short Message Peer-to-Peer session. This specifies the maximum amount of time to wait for the session Bind to be received.")
_CdsmrSmppDestRemotePortNumber_Type = InetPortNumber
_CdsmrSmppDestRemotePortNumber_Object = MibTableColumn
cdsmrSmppDestRemotePortNumber = _CdsmrSmppDestRemotePortNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 1, 4, 1, 9),
    _CdsmrSmppDestRemotePortNumber_Type()
)
cdsmrSmppDestRemotePortNumber.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrSmppDestRemotePortNumber.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrSmppDestRemotePortNumber.setDescription("Remote port number used to establish short message peer-to-peer protocol session.")
_CdsmrSmppDestRemoteIpAddrType_Type = InetAddressType
_CdsmrSmppDestRemoteIpAddrType_Object = MibTableColumn
cdsmrSmppDestRemoteIpAddrType = _CdsmrSmppDestRemoteIpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 1, 4, 1, 10),
    _CdsmrSmppDestRemoteIpAddrType_Type()
)
cdsmrSmppDestRemoteIpAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrSmppDestRemoteIpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrSmppDestRemoteIpAddrType.setDescription("This object contains the type of the remote IP address used to create an session.")
_CdsmrSmppDestRemoteIpAddress_Type = InetAddress
_CdsmrSmppDestRemoteIpAddress_Object = MibTableColumn
cdsmrSmppDestRemoteIpAddress = _CdsmrSmppDestRemoteIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 1, 4, 1, 11),
    _CdsmrSmppDestRemoteIpAddress_Type()
)
cdsmrSmppDestRemoteIpAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrSmppDestRemoteIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrSmppDestRemoteIpAddress.setDescription("This object contains the remote IP address used to create the session.")
_CdsmrSmppDestProfileName_Type = CmlrName
_CdsmrSmppDestProfileName_Object = MibTableColumn
cdsmrSmppDestProfileName = _CdsmrSmppDestProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 1, 4, 1, 12),
    _CdsmrSmppDestProfileName_Type()
)
cdsmrSmppDestProfileName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrSmppDestProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrSmppDestProfileName.setDescription("Specifies Profile from cdsmrSmppProfileTable table to define common default parameters for destination.")


class _CdsmrSmppDestState_Type(Integer32):
    """Custom type cdsmrSmppDestState based on Integer32"""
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
          ("inactive", 2),
          ("open", 3))
    )


_CdsmrSmppDestState_Type.__name__ = "Integer32"
_CdsmrSmppDestState_Object = MibTableColumn
cdsmrSmppDestState = _CdsmrSmppDestState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 1, 4, 1, 13),
    _CdsmrSmppDestState_Type()
)
cdsmrSmppDestState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdsmrSmppDestState.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrSmppDestState.setDescription("Current state of destination. 'active' - Destination is available. 'inactive' - Destination is unvailable. 'open' - Device is listening on port for destination to establish connection.")
_CdsmrSmppDestSentRequests_Type = Counter32
_CdsmrSmppDestSentRequests_Object = MibTableColumn
cdsmrSmppDestSentRequests = _CdsmrSmppDestSentRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 1, 4, 1, 14),
    _CdsmrSmppDestSentRequests_Type()
)
cdsmrSmppDestSentRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdsmrSmppDestSentRequests.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrSmppDestSentRequests.setUnits("requests")
if mibBuilder.loadTexts:
    cdsmrSmppDestSentRequests.setDescription("Number of SMS requests sent to destination.")
_CdsmrSmppDestRcvdRequests_Type = Counter32
_CdsmrSmppDestRcvdRequests_Object = MibTableColumn
cdsmrSmppDestRcvdRequests = _CdsmrSmppDestRcvdRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 1, 4, 1, 15),
    _CdsmrSmppDestRcvdRequests_Type()
)
cdsmrSmppDestRcvdRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdsmrSmppDestRcvdRequests.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrSmppDestRcvdRequests.setUnits("requests")
if mibBuilder.loadTexts:
    cdsmrSmppDestRcvdRequests.setDescription("Number of SMS requests received from destination.")
_CdsmrSmppDestSentResponses_Type = Counter32
_CdsmrSmppDestSentResponses_Object = MibTableColumn
cdsmrSmppDestSentResponses = _CdsmrSmppDestSentResponses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 1, 4, 1, 16),
    _CdsmrSmppDestSentResponses_Type()
)
cdsmrSmppDestSentResponses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdsmrSmppDestSentResponses.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrSmppDestSentResponses.setUnits("responses")
if mibBuilder.loadTexts:
    cdsmrSmppDestSentResponses.setDescription("Number of SMS responses sent to destination.")
_CdsmrSmppDestRcvdResponses_Type = Counter32
_CdsmrSmppDestRcvdResponses_Object = MibTableColumn
cdsmrSmppDestRcvdResponses = _CdsmrSmppDestRcvdResponses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 1, 4, 1, 17),
    _CdsmrSmppDestRcvdResponses_Type()
)
cdsmrSmppDestRcvdResponses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdsmrSmppDestRcvdResponses.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrSmppDestRcvdResponses.setUnits("responses")
if mibBuilder.loadTexts:
    cdsmrSmppDestRcvdResponses.setDescription("Number of SMS responses received from destination.")
_CdsmrSmppDestRowStatus_Type = RowStatus
_CdsmrSmppDestRowStatus_Object = MibTableColumn
cdsmrSmppDestRowStatus = _CdsmrSmppDestRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 1, 4, 1, 18),
    _CdsmrSmppDestRowStatus_Type()
)
cdsmrSmppDestRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsmrSmppDestRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdsmrSmppDestRowStatus.setDescription("The object is used by a management station to create or delete the row entry in cdsmrSmppDestTable following the RowStatus textual convention.")
_CiscoItpDsmrSmppMIBConform_ObjectIdentity = ObjectIdentity
ciscoItpDsmrSmppMIBConform = _CiscoItpDsmrSmppMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 2)
)
_CiscoItpDsmrSmppMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoItpDsmrSmppMIBCompliances = _CiscoItpDsmrSmppMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 2, 1)
)
_CiscoItpDsmrSmppMIBGroups_ObjectIdentity = ObjectIdentity
ciscoItpDsmrSmppMIBGroups = _CiscoItpDsmrSmppMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 2, 2)
)

# Managed Objects groups

ciscoItpDsmrSmppGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 2, 2, 1)
)
ciscoItpDsmrSmppGroup.setObjects(
      *(("CISCO-ITP-DSMR-SMPP-MIB", "cdsmrSmppSessionStateNotifEnable"),
        ("CISCO-ITP-DSMR-SMPP-MIB", "cdsmrSmppProfileBindType"),
        ("CISCO-ITP-DSMR-SMPP-MIB", "cdsmrSmppProfileInactivityTimer"),
        ("CISCO-ITP-DSMR-SMPP-MIB", "cdsmrSmppProfileKeepaliveTimer"),
        ("CISCO-ITP-DSMR-SMPP-MIB", "cdsmrSmppProfileCallingParty"),
        ("CISCO-ITP-DSMR-SMPP-MIB", "cdsmrSmppProfileResponseTimer"),
        ("CISCO-ITP-DSMR-SMPP-MIB", "cdsmrSmppProfileSendWindow"),
        ("CISCO-ITP-DSMR-SMPP-MIB", "cdsmrSmppProfileSessionInitTimer"),
        ("CISCO-ITP-DSMR-SMPP-MIB", "cdsmrSmppProfileRowStatus"),
        ("CISCO-ITP-DSMR-SMPP-MIB", "cdsmrSmppSessionLocalIpAddrType"),
        ("CISCO-ITP-DSMR-SMPP-MIB", "cdsmrSmppSessionLocalIpAddress"),
        ("CISCO-ITP-DSMR-SMPP-MIB", "cdsmrSmppSessionDynamicDest"),
        ("CISCO-ITP-DSMR-SMPP-MIB", "cdsmrSmppSessionRowStatus"),
        ("CISCO-ITP-DSMR-SMPP-MIB", "cdsmrSmppDestBindType"),
        ("CISCO-ITP-DSMR-SMPP-MIB", "cdsmrSmppDestInactivityTimer"),
        ("CISCO-ITP-DSMR-SMPP-MIB", "cdsmrSmppDestKeepaliveTimer"),
        ("CISCO-ITP-DSMR-SMPP-MIB", "cdsmrSmppDestCallingParty"),
        ("CISCO-ITP-DSMR-SMPP-MIB", "cdsmrSmppDestResponseTimer"),
        ("CISCO-ITP-DSMR-SMPP-MIB", "cdsmrSmppDestSendWindow"),
        ("CISCO-ITP-DSMR-SMPP-MIB", "cdsmrSmppDestRemotePortNumber"),
        ("CISCO-ITP-DSMR-SMPP-MIB", "cdsmrSmppDestSessionInitTimer"),
        ("CISCO-ITP-DSMR-SMPP-MIB", "cdsmrSmppDestRemoteIpAddrType"),
        ("CISCO-ITP-DSMR-SMPP-MIB", "cdsmrSmppDestRemoteIpAddress"),
        ("CISCO-ITP-DSMR-SMPP-MIB", "cdsmrSmppDestProfileName"),
        ("CISCO-ITP-DSMR-SMPP-MIB", "cdsmrSmppDestState"),
        ("CISCO-ITP-DSMR-SMPP-MIB", "cdsmrSmppDestSentRequests"),
        ("CISCO-ITP-DSMR-SMPP-MIB", "cdsmrSmppDestRcvdRequests"),
        ("CISCO-ITP-DSMR-SMPP-MIB", "cdsmrSmppDestSentResponses"),
        ("CISCO-ITP-DSMR-SMPP-MIB", "cdsmrSmppDestRcvdResponses"),
        ("CISCO-ITP-DSMR-SMPP-MIB", "cdsmrSmppDestRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoItpDsmrSmppGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoItpDsmrSmppGroup.setDescription("A collection of objects providing information used to configure Short Message Peer-to-Peer Protocol.")


# Notification objects

ciscoItpDsmrSmppSessionState = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 0, 1)
)
ciscoItpDsmrSmppSessionState.setObjects(
      *(("CISCO-ITP-GSP-MIB", "cgspEventSequenceNumber"),
        ("CISCO-ITP-GSP-MIB", "cgspCLLICode"),
        ("CISCO-ITP-DSMR-SMPP-MIB", "cdsmrSmppDestState"))
)
if mibBuilder.loadTexts:
    ciscoItpDsmrSmppSessionState.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoItpDsmrSmppSessionState.setDescription("This notification is generated whenever UCP destination changes states. This notification provides information on the availablity of the destination to receive and process packets using the SMPP protocol.")


# Notifications groups

ciscoItpDsmrSmppNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 2, 2, 2)
)
ciscoItpDsmrSmppNotificationsGroup.setObjects(
    ("CISCO-ITP-DSMR-SMPP-MIB", "ciscoItpDsmrSmppSessionState")
)
if mibBuilder.loadTexts:
    ciscoItpDsmrSmppNotificationsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoItpDsmrSmppNotificationsGroup.setDescription("DSMR Short Message Peer-to-Peer Protocol notification objects.")


# Agent capabilities


# Module compliance

ciscoItpDsmrSmppMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 1301, 2, 1, 1)
)
ciscoItpDsmrSmppMIBCompliance.setObjects(
      *(("CISCO-ITP-DSMR-SMPP-MIB", "ciscoItpDsmrSmppGroup"),
        ("CISCO-ITP-DSMR-SMPP-MIB", "ciscoItpDsmrSmppNotificationsGroup"))
)
if mibBuilder.loadTexts:
    ciscoItpDsmrSmppMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoItpDsmrSmppMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco CISCO-ITP-MLR-MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ITP-DSMR-SMPP-MIB",
    **{"CdsmrSmppInactivityTimer": CdsmrSmppInactivityTimer,
       "CdsmrSmppResponseTimer": CdsmrSmppResponseTimer,
       "CdsmrSmppSendWindow": CdsmrSmppSendWindow,
       "CdsmrSmppSessionInitTimer": CdsmrSmppSessionInitTimer,
       "CdsmrSmppBindType": CdsmrSmppBindType,
       "CdsmrSmppKeepaliveTimer": CdsmrSmppKeepaliveTimer,
       "ciscoItpDsmrSmppMIB": ciscoItpDsmrSmppMIB,
       "ciscoItpDsmrSmppMIBNotifs": ciscoItpDsmrSmppMIBNotifs,
       "ciscoItpDsmrSmppSessionState": ciscoItpDsmrSmppSessionState,
       "ciscoItpDsmrSmppMIBObjects": ciscoItpDsmrSmppMIBObjects,
       "cdsmrSmppScalars": cdsmrSmppScalars,
       "cdsmrSmppSessionStateNotifEnable": cdsmrSmppSessionStateNotifEnable,
       "cdsmrSmppProfileTable": cdsmrSmppProfileTable,
       "cdsmrSmppProfileTableEntry": cdsmrSmppProfileTableEntry,
       "cdsmrSmppProfileName": cdsmrSmppProfileName,
       "cdsmrSmppProfileBindType": cdsmrSmppProfileBindType,
       "cdsmrSmppProfileInactivityTimer": cdsmrSmppProfileInactivityTimer,
       "cdsmrSmppProfileKeepaliveTimer": cdsmrSmppProfileKeepaliveTimer,
       "cdsmrSmppProfileCallingParty": cdsmrSmppProfileCallingParty,
       "cdsmrSmppProfileResponseTimer": cdsmrSmppProfileResponseTimer,
       "cdsmrSmppProfileSendWindow": cdsmrSmppProfileSendWindow,
       "cdsmrSmppProfileSessionInitTimer": cdsmrSmppProfileSessionInitTimer,
       "cdsmrSmppProfileRowStatus": cdsmrSmppProfileRowStatus,
       "cdsmrSmppSessionTable": cdsmrSmppSessionTable,
       "cdsmrSmppSessionTableEntry": cdsmrSmppSessionTableEntry,
       "cdsmrSmppSessionLocalPortNumber": cdsmrSmppSessionLocalPortNumber,
       "cdsmrSmppSessionLocalIpAddrType": cdsmrSmppSessionLocalIpAddrType,
       "cdsmrSmppSessionLocalIpAddress": cdsmrSmppSessionLocalIpAddress,
       "cdsmrSmppSessionDynamicDest": cdsmrSmppSessionDynamicDest,
       "cdsmrSmppSessionRowStatus": cdsmrSmppSessionRowStatus,
       "cdsmrSmppDestTable": cdsmrSmppDestTable,
       "cdsmrSmppDestTableEntry": cdsmrSmppDestTableEntry,
       "cdsmrSmppDestName": cdsmrSmppDestName,
       "cdsmrSmppDestBindType": cdsmrSmppDestBindType,
       "cdsmrSmppDestInactivityTimer": cdsmrSmppDestInactivityTimer,
       "cdsmrSmppDestKeepaliveTimer": cdsmrSmppDestKeepaliveTimer,
       "cdsmrSmppDestCallingParty": cdsmrSmppDestCallingParty,
       "cdsmrSmppDestResponseTimer": cdsmrSmppDestResponseTimer,
       "cdsmrSmppDestSendWindow": cdsmrSmppDestSendWindow,
       "cdsmrSmppDestSessionInitTimer": cdsmrSmppDestSessionInitTimer,
       "cdsmrSmppDestRemotePortNumber": cdsmrSmppDestRemotePortNumber,
       "cdsmrSmppDestRemoteIpAddrType": cdsmrSmppDestRemoteIpAddrType,
       "cdsmrSmppDestRemoteIpAddress": cdsmrSmppDestRemoteIpAddress,
       "cdsmrSmppDestProfileName": cdsmrSmppDestProfileName,
       "cdsmrSmppDestState": cdsmrSmppDestState,
       "cdsmrSmppDestSentRequests": cdsmrSmppDestSentRequests,
       "cdsmrSmppDestRcvdRequests": cdsmrSmppDestRcvdRequests,
       "cdsmrSmppDestSentResponses": cdsmrSmppDestSentResponses,
       "cdsmrSmppDestRcvdResponses": cdsmrSmppDestRcvdResponses,
       "cdsmrSmppDestRowStatus": cdsmrSmppDestRowStatus,
       "ciscoItpDsmrSmppMIBConform": ciscoItpDsmrSmppMIBConform,
       "ciscoItpDsmrSmppMIBCompliances": ciscoItpDsmrSmppMIBCompliances,
       "ciscoItpDsmrSmppMIBCompliance": ciscoItpDsmrSmppMIBCompliance,
       "ciscoItpDsmrSmppMIBGroups": ciscoItpDsmrSmppMIBGroups,
       "ciscoItpDsmrSmppGroup": ciscoItpDsmrSmppGroup,
       "ciscoItpDsmrSmppNotificationsGroup": ciscoItpDsmrSmppNotificationsGroup}
)
